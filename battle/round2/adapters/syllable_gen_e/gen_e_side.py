"""Bystroushaak's gen_e, "the scribe's manual" (MIT, github.com/Bystroushaak/lets_crack_voynich) on the battle's layout.
Only Currier B (B1, B2) and only in his shortened alphabet. The original file is imported unedited; its three missing
helpers (facts, repeats, lines) are only needed for scoring and loading, so empty stand-ins are put in their place.
OUR CHANGES, all here:
 1. tables() is counted on the learning sheets, the line shape comes from the layout (he uses all of Currier B for both).
 2. Glued words (GLUE: a space left out) would leave a line one word short. Places are added until the line has its count.
 3. Settings are arguments anyway (BEST = as published).
usage: gen_e_side.py write best|refit [B1 B2] | fit B1 | shorten IN OUT"""
import sys,random,json,types,itertools; from collections import Counter,defaultdict
from files import *
sys.dont_write_bytecode=True; sys.path.insert(0,str(RIV/"fox/scripts")); sys.path.insert(0,str(RIV/"fox/scripts/archive"))
def covered(words,n):
    """OUR stand-in for the missing repeats.covered: share of words inside a run of n words that occurs more than once"""
    c=Counter(tuple(words[i:i+n]) for i in range(len(words)-n+1)); hit=set()
    for i in range(len(words)-n+1):
        if c[tuple(words[i:i+n])]>1: hit.update(range(i,i+n))
    return len(hit)/max(len(words),1)
for n,a in (("facts",dict(FACTS={},score=None)),("repeats",dict(covered=covered)),("lines",dict(voynich_paragraphs=None))):
    m=types.ModuleType(n); m.__dict__.update(a); sys.modules[n]=m
import gen_e as G
# ---------- his alphabet: t as k, f as p, sh as ch, aiin as ain (docstring of gen_e, write_recipe). Rare signs {..} @..; untouched
TOK=re.compile(r"\{[^}]*\}|@\d+;|c[ktpf]h|[cs]h|[A-Za-z]|.")
MAP={"cth":"ckh","cfh":"cph","sh":"ch","t":"k","f":"p"}
def short(w):
    g=[MAP.get(x,x) for x in TOK.findall(w)]; o=[]
    for i,x in enumerate(g):
        if x=="i" and o and o[-1]=="i":
            j=i
            while j<len(g) and g[j]=="i": j+=1
            if j<len(g) and g[j]=="n": continue      # a run of i before n counts as one i; other runs stay
        o.append(x)
    return "".join(o)
def short_text(s):
    return "\n".join(r if r[:1] in "#@" and r[:1] or not r.strip() else r[:2]+" ".join(short(w) for w in r[2:].replace("."," ").split()) for r in s.splitlines())+"\n"
glyphs=lambda w:tuple(TOK.findall(w))
def write(shape,t,rng,echo,glue,taste_width,vertical,reuse,fresh):
    """his generate(), word choice copied line for line; `plant` left out; change 2 marked"""
    P_FIRST,NEAR,SAFE,SHEET,DRIFT,liked=G.P_FIRST,G.NEAR,G.SAFE,G.SHEET,G.DRIFT,G.liked
    output=[]; written=0; taste={}
    for paragraph in shape:
        new_paragraph=[]; above=None; history=[]
        for number,n in enumerate(paragraph):
            out=[]; recent=[]; previous="^"; position=-1; places=n                 # change 2: places grows by one per glued word
            while position+1<places or len(out)<n:
                position+=1
                if written%SHEET==0: taste={}
                elif written%DRIFT==0 and taste: del taste[rng.choice(list(taste))]
                written+=1; final=position==places-1
                for _ in range(60):
                    draw=rng.random()
                    if history and draw<reuse: core,ending=rng.choice(history[-NEAR:])
                    else:
                        if recent and draw<reuse+echo: core=rng.choice(recent[-3:])
                        else:
                            core=rng.choices(t["stock"],weights=t["weights"])[0]
                            if rng.random()<fresh:
                                place=rng.randrange(1,len(core)+1) if core else 0; extra=rng.choice(SAFE)
                                if extra not in core[max(place-1,0):place+1]: core=core[:place]+(extra,)+core[place:]
                        row=t["ending_final"] if final and rng.random()<0.8 else t["ending_by_core"].get(core) or t["ending_all"]
                        ending=rng.choices(list(row),weights=list(row.values()))[0]
                    stem=core+ending
                    if len(stem)==1 and rng.random()<0.6: continue
                    if ending==("a","m") and not final and rng.random()<0.9: continue
                    if "p" in core and number>0 and rng.random()<0.8: continue
                    if len(out)>=2 and out[-1][-len(stem):]==stem and out[-2][-len(stem):]==stem: continue
                    if sum(1 for w in out if w[-len(stem):]==stem)>=2 and rng.random()<0.8: continue
                    if not stem: continue
                    liking=liked(taste,("e",ending),taste_width,rng)*(liked(taste,("c",core[:1]),taste_width,rng) if core else 0.6)
                    fit=1.0 if previous=="^" else min(t["lift"].get((previous,stem[0]),0.2)/3,1)
                    if rng.random()>=fit*liking: continue
                    options=t["begin"].get((previous,stem[0])) or Counter({():1})
                    prefix=rng.choices(list(options),weights=list(options.values()))[0]; word=prefix+stem
                    if position==0 and above and word[0]==above and rng.random()<vertical: continue
                    break
                if number==0 and rng.random()<P_FIRST:
                    if core[:2]==("k","ch"): word=prefix+("p",)+core[1:]+ending
                    elif "ckh" in core: word=prefix+tuple("cph" if g=="ckh" else g for g in core)+ending
                if number==0 and position==0:
                    gallows=rng.choices(list(t["first_gallows"]),weights=list(t["first_gallows"].values()))[0]; word=(gallows,)+(stem[1:] if stem[0] in ("k","p") else stem)
                if position==0: above=word[0]
                if final and n>3 and rng.random()<0.02: word=word+("g",)
                recent.append(core); history.append((core,ending)); previous=word[-1]
                if out and rng.random()<glue and len(out[-1])+len(word)<=12: out[-1]=out[-1]+word; places+=1
                else: out.append(word)
            new_paragraph.append(out)
        output.append(new_paragraph)
    return output
def learn(r,code): return [[[glyphs(short(code.dec(w))) for w in l] for l in p] for p in paragraphs(read(B/f"give/{r}.learn.txt",code))]
shape=lambda T:[[len(l) for l in p] for p in T]
# ---------- refit: his GRID idea with his own unit_tests as the yardstick (his 21 facts are not in the download)
VAL=dict(echo=(.0,.05,.10,.15,.2),glue=(0.,.012,.025,.035,.05),taste=(.2,.35,.5,.7,.9,1.2),vertical=(0.,.2,.35,.6,.8),reuse=(0.,.06,.12,.17,.22),fresh=(0.,.03,.05,.08,.12,.2,.3,.4))
def yard(T):
    u=G.unit_tests(T); W=["".join(w) for p in T for l in p for w in l]; c=Counter(W)
    # his seven numbers without no. 2 (shuffled control), 3 (needs several SHEETs of text) and 6 (chance level); plus one-off share and stock of words, OUR addition, or nothing would hold "fresh"
    return dict(runs=u[0],same_first=u[3],core_echo=u[4],glued=u[6],one_off=sum(v==1 for v in c.values())/len(W),types=len(c)/len(W))
def trial(a):
    r,cfg,seeds=a; T=learn(r,Code()); real=yard(T); t=G.tables(T); X=[yard(write(shape(T),t,random.Random(s),*cfg)) for s in seeds]
    return sum(min(2,abs(sum(x[k] for x in X)/len(X)-real[k])/max(abs(real[k]),.01)) for k in real)/len(real)
def fit(r):
    from concurrent.futures import ProcessPoolExecutor
    S=tuple(range(20,32)); K=list(VAL); cur=tuple(G.BEST)
    with ProcessPoolExecutor(2) as pool:
        best=start=trial((r,cur,S))
        for rnd in (1,2,3):
            before=cur
            for i,k in enumerate(K):
                c=[cur[:i]+(v,)+cur[i+1:] for v in VAL[k] if v!=cur[i]]
                for x,e in zip(c,pool.map(trial,[(r,x,S) for x in c])):
                    if e<best: best,cur=e,x
            print(r,rnd,cur,round(best,3),flush=True)
            if cur==before: break
        F=tuple(range(500,520)); a,b=pool.map(trial,[(r,tuple(G.BEST),F),(r,cur,F)])
    o=dict(settings=dict(zip(K,cur)),published_error=start,search_error=best,published_fresh_seeds_error=a,fresh_seeds_error=b); (Path(__file__).parent/f"gen_e_refit.{r}.json").write_text(json.dumps(o,indent=1)); print(o)
def config(kind,r): return tuple(G.BEST) if kind=="best" else tuple(json.load(open(Path(__file__).parent/f"gen_e_refit.{r}.json"))["settings"].values())
def texts(kind,r,seeds,layout=None):
    code=Code(); T=learn(r,code); lay=read(layout or B/f"give/{r}.layout.txt"); sh=shape(paragraphs(lay)); t=G.tables(T); cfg=config(kind,r); W=[write(sh,t,random.Random(s),*cfg) for s in seeds]
    return "".join(fill(lay,[[["".join(w) for w in l] for l in p] for p in x],code,i) for i,x in enumerate(W)),W,T
NAME=dict(best="gen_e_as_published",refit="gen_e_refitted"); SIDE=OUT/"side_match_short_alphabet"
if __name__=="__main__":
    if sys.argv[1]=="fit": fit(sys.argv[2])
    elif sys.argv[1]=="shorten": Path(sys.argv[3]).write_text(short_text(Path(sys.argv[2]).read_text(encoding="utf8")),encoding="utf8")
    else:
        for r in sys.argv[3:] or ["B1","B2"]:
            k=sys.argv[2]; t,_,_=texts(k,r,range(9000,9040)); (SIDE/f"{NAME[k]}.{r}.txt").write_text(f"# Bystroushaak's gen_e, {NAME[k]}, round {r}, SHORTENED ALPHABET (side match only), 40 texts, seeds 9000 to 9039\n"+t,encoding="utf8"); print(NAME[k],r,flush=True)
