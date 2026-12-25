"""SachekDenis's syllable generator (MIT, github.com/SachekDenis/voynich-fingerprint) on the battle's layout.
The author's files are imported unedited. OUR CHANGES, all here:
 1. Laid(ArtGenerator).document_on(): his document() with the text shape given (lines, words per line) instead of
    drawn. All draws of words are his, in his order. The letter budget of a line, which he draws from all learning lines,
    is drawn from learning lines with the same number of words, else he would overfill or underfill every line.
 2. His finish() sets the share of gallows at line starts from the TEST pages. Here from the learning sheets.
 3. Options his frozen settings leave switched off are left out of document_on().
usage: syllable.py write frozen|refit [A1 ...] | fit A1"""
import sys,random,json; from collections import Counter
from files import *
sys.dont_write_bytecode=True; sys.path.insert(0,str(RIV/"syllable/analysis"))
from voynich_generator import apply_bpe,BOS
from voynich_artgen import ArtGenerator
import voynich_artgen,section_transfer as ST
from tier2_metrics import measure_document
import voynich_lib as V
FROZEN=json.load(open(RIV/"syllable/frozen/FROZEN_CONFIG.json",encoding="utf8"))
class Laid(ArtGenerator):
    def prepare(s,train_doc):
        s.byn={}
        for p in train_doc:
            for i,l in enumerate(p): s.byn.setdefault(i==len(p)-1,{}).setdefault(len(l),[]).append(sum(map(len,l)))
        s.byn={f:s.byn.get(f) or s.byn[not f] for f in (True,False)}
    def budget(s,n,last,rng):
        d=s.byn[last]
        for w in range(0,99):
            pool=[c*n/m for m in range(n-w,n+w+1) for c in d.get(m,[])]
            if len(pool)>=5 or (pool and w>40): return max(1,round(rng.choice(pool)))
        return max(1,round(rng.choice(pool)))
    def document_on(s,shape,seed,cfg,gallows=("t","k","p","f")):
        rng=random.Random(seed+4242); out=[]; prev_word=""; stream_prev=BOS; buf=[]; recent=Counter(); q=[]; W=cfg["recency_window"]
        assert not cfg["copy_decay"] and not cfg["use_onset"] and cfg["cross_onset"]
        for para in shape:
            P=[]
            for li,n in enumerate(para):
                B_=s.budget(n,li==len(para)-1,rng); line=[]; used=0
                while len(line)<n:
                    w=None; room=(B_-used) if cfg["line_fit"] else None
                    if prev_word and rng.random()<cfg["p_repeat"]: w=prev_word
                    if w is None and prev_word in s.pair_next:
                        if rng.random()<cfg["p_pair"]: ws,cs=s.pair_next[prev_word]; w=rng.choices(ws,weights=cs,k=1)[0]
                    if w is None and buf and rng.random()<cfg["p_copy"]: w=s.m.mutate(buf[rng.randrange(len(buf))],rng)
                    if not w: w=s._draw_onset(prev_word,rng,recent=recent,recency_alpha=cfg["recency_alpha"],gallows_scale=cfg["gallows_scale"],tries=200,room=room)
                    if not line and rng.random()<s.line_gallows_p and not any(w.startswith(x) for x in gallows): w=rng.choice(gallows)+w
                    line.append(w); buf.append(w); recent[w]+=1; q.append(w)
                    if len(buf)>cfg["buffer_size"]: buf.pop(0)
                    if len(q)>W:
                        old=q.pop(0); recent[old]-=1
                        if recent[old]<=0: del recent[old]
                    used+=len(w); prev_word=w
                P.append(line)
            out.append(P)
        return out
ST.ArtGenerator=Laid
def build(doc,cfg):
    g=ST.build([w for p in doc for l in p for w in l],merges=cfg["merges"]); return tune(g,doc,cfg)
def tune(g,doc,cfg):
    ST.finish(g,doc,doc,cfg)   # his function; the third argument (test pages in his code) is the learning text
    g.prepare(doc); return g
shape=lambda doc:[[len(l) for l in p] for p in doc]
def features(doc):
    t2,w=measure_document(doc); r=[(0,0,0,0,x) for x in w]; b=V.basic_stats(r); h=V.char_entropy(r)
    t1=dict(ttr=b["type_token_ratio"],hapax=b["hapax_ratio"],hapax_types=b["hapax_of_types"],h0=h[0],h1=h[1],h2=h[2],word_entropy=V.word_entropy(r)[0],length=sum(map(len,w))/len(w)); return t1,t2
def error(gen,real):
    """percent error as in his compare(); mean of our tier 1 stand-in and his tier 2"""
    o=[]
    for a,b in zip(gen,real):
        ks=[k for k in b if k not in ("lines","paras","para lines mean","words per line mean")]
        o.append(sum(abs(a[k]-b[k])/abs(b[k])*100 if abs(b[k])>1e-9 else abs(a[k])*100 for k in ks)/len(ks))
    return sum(o)/2
# ---------- refit: learn on one parity of the LEARNING leaves, compare with the other, both ways (his own kind of split)
def split(r):
    code=Code(); rows=read(B/f"give/{r}.learn.txt",code); D=[[],[]]; cur=[]; par=0
    for k,ws in rows:
        if k.startswith("@page"): par=int(re.search(r"\d+",k)[0])%2
        (D[par]).append((k,ws))
    return [paragraphs(x) for x in D]
GRID=dict(merges=(10,20,30,45,60,100,140,200),p_pair=(0.,.1,.2,.28,.36),p_copy=(0.,.03,.08,.15,.25),recency_alpha=(0.,.3,.6,1.2),p_repeat=(0.,.005,.01,.02),gallows_scale=(.7,.85,1.),fit_penalty=(.5,.75,1.))
def trial(a):
    r,cfg,seeds=a; D=split(r); e=[]
    for i in (0,1):
        g=build(D[i],cfg); real=features(D[1-i]); e+=[error(features(g.document_on(shape(D[1-i]),s,cfg)),real) for s in seeds]
    return sum(e)/len(e)
def fit(r):
    from concurrent.futures import ProcessPoolExecutor
    S=(7,21,44); cur=dict(FROZEN); log=[]
    with ProcessPoolExecutor(2) as pool:
        best=trial((r,cur,S)); start=best
        for rnd in (1,2):
            before=dict(cur)
            for k,vs in GRID.items():
                c=[{**cur,k:v} for v in vs if v!=cur[k]]
                for x,e in zip(c,pool.map(trial,[(r,x,S) for x in c])):
                    if e<best: best,cur=e,x
                print(r,rnd,k,cur[k],round(best,2),flush=True)
            if cur==before: break
        F=tuple(range(100,110)); a,b=pool.map(trial,[(r,dict(FROZEN),F),(r,cur,F)])
    o=dict(settings={k:cur[k] for k in GRID},search_error=best,frozen_search_error=start,fresh_seeds_error=b,frozen_fresh_seeds_error=a)
    (Path(__file__).parent/f"syllable_refit.{r}.json").write_text(json.dumps(o,indent=1)); print(o)
def config(kind,r):
    return dict(FROZEN) if kind=="frozen" else {**FROZEN,**json.load(open(Path(__file__).parent/f"syllable_refit.{r}.json"))["settings"]}
def texts(kind,r,seeds,layout=None):
    code=Code(); doc=paragraphs(read(B/f"give/{r}.learn.txt",code)); lay=read(layout or B/f"give/{r}.layout.txt"); sh=shape(paragraphs(lay)); cfg=config(kind,r); g=build(doc,cfg)
    return "".join(fill(lay,g.document_on(sh,s,cfg),code,i) for i,s in enumerate(seeds)),g,doc
NAME=dict(frozen="syllable_as_published",refit="syllable_refitted")
if __name__=="__main__":
    if sys.argv[1]=="fit": fit(sys.argv[2])
    else:
        for r in sys.argv[3:] or ["A1","A2","B1","B2"]:
            k=sys.argv[2]; t,_,_=texts(k,r,range(9000,9040)); (OUT/f"{NAME[k]}.{r}.txt").write_text(f"# SachekDenis's syllable generator, {NAME[k]}, round {r}, 40 texts, seeds 9000 to 9039\n"+t,encoding="utf8"); print(NAME[k],r,flush=True)
