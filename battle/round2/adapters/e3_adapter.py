"""Adapter for E3 / HGR2 by Sebastian Beyer (github.com/beyse/voynich, CC0). His files in data/raw/rivals/e3 are imported unedited.
OUR changes: file reading, rare signs as single stand-in letters, line lengths (he is given the real line's letter count, this battle
gives word counts only), and a cache that only saves time. Reads give/<round>.learn.txt and give/<round>.layout.txt, nothing else of the book.
  e3_adapter.py refit A1 [procs]     his own search on the learning sheets -> e3_refit.A1.json
  e3_adapter.py write A1 published|refitted [texts] [procs]
"""
import sys,re,json,random,time; from pathlib import Path; from collections import defaultdict; from concurrent.futures import ProcessPoolExecutor
sys.dont_write_bytecode=True
H=Path(__file__).resolve().parent; R2=H.parent; B=R2.parent; RIVAL=B.parent/"data/raw/rivals/e3"; sys.path.insert(0,str(RIVAL))
import numpy as np
from mechanism import e3 as E3, e2 as E2, tests as T
from mechanism.corpus import Corpus,Ln,Pg,eva_units
META={"A":("A","H","1"),"B":("B","S","3")}               # language, section, hand: one value for all sheets of a match
SIGN=re.compile(r"\{[^}]*\}|@\d+;"); ENC={}; DEC={}
def enc(w):
    def f(m):
        g=m.group()
        if g not in ENC: c=chr(0xE000+len(ENC)); ENC[g]=c; DEC[c]=g
        return ENC[g]
    return SIGN.sub(f,w)
dec=lambda w:"".join(DEC.get(c,c) for c in w)
def read(path,rnd):
    """-> Corpus. Quire = letter of the sheet name; a line is paragraph-final if a P line or the page's end follows"""
    la,se,ha=META[rnd[0]]; pages=[]; sheet=None; starts={}
    for r in Path(path).read_text(encoding="utf8").splitlines():
        if not r.strip() or r[0]=="#": continue
        k,_,v=r.partition(" ")
        if k=="@text": continue
        if k=="@sheet": sheet=v
        elif k=="@page": p=Pg(id=v,lines=[],hand=ha,quire=sheet[0],section=se,lang=la); p.sheet=sheet; pages.append(p); starts[v]=[]
        else: p.lines.append(Ln(toks=[enc(w) for w in v.replace("."," ").split()],para_final=False,eligible=True)); starts[p.id].append(k=="P")
    for p in pages:
        s=starts[p.id]
        for i,l in enumerate(p.lines): l.para_final=i+1==len(s) or s[i+1]; l.start=s[i]
    return Corpus(rnd,pages,"eva","V")
class Fast(E3.HGR2):
    """same answers as his, remembered while the tilt stays the same (one line)"""
    _k=None
    def dist(self,ctx,gm,qm,prm,lt,allow):
        k=(id(gm),id(qm),id(prm),tuple(lt.values())) if self._k is None else self._k
        if k!=getattr(self,"_last",None): self._last=k; self._m={}
        q=(ctx,tuple(sorted(allow)))
        if q not in self._m: self._m[q]=super().dist(ctx,gm,qm,prm,lt,allow)
        return self._m[q]
    # ---- line lengths: letter counts of all learning lines of the same kind (paragraph end or not). Drawing one, writing his line and keeping it
    # only if the word count fits = his program, given the word count. (First try, dropped: lengths of lines with the same word count. It made words too long.)
    def learn_lengths(self,train):
        self.L=defaultdict(list)
        for p in train.pages:
            for l in p.lines: self.L["%" if l.para_final else "$"].append(len(" ".join(l.toks)))
    def line_n(self,n,end,gm,qm,prm,lt,hist,rng,tries=1500):
        """his _line_c1, unchanged in its choices; a line with another number of words is thrown away and written again"""
        h0=len(hist)
        for t in range(tries+1):
            force=t==tries; tg=rng.choice(self.L[end]); s,toks="",[]; del hist[h0:]
            while True:
                rem=tg-len(s)-(1 if s else 0); final=rem<=5 or len(toks)>=30
                if force: final=len(toks)==n-1
                if final!=(len(toks)==n-1): break       # wrong number of words: again
                pre=s+(" " if s else "")
                if final:
                    c=[self.sample_token(pre,gm,qm,prm,lt,rng) for _ in range(20)]; w=[self.p_end(pre+x,end,gm,qm,prm,lt) for x in c]
                    self._emit(s,rng.choices(c,w)[0] if sum(w)>0 else rng.choice(c),toks,hist,prm,rng); self.stat[0]+=1; self.stat[1]+=force; self.stat[2]+=t; return toks
                tok=self._choose_recent(hist,prm,rng) if hist and rng.random()<prm["rho"] else self.sample_token(pre,gm,qm,prm,lt,rng)
                s=self._emit(s,tok,toks,hist,prm,rng)
    def write(self,layout,prm,seed):
        """his generate(), but the layout's words are only counted"""
        rng=random.Random(seed); pages=[]; self.stat=[0,0,0]
        for p in layout.pages:
            gm,qm=self.model_for(p),self.quire.get(p.quire); lt={c:prm["sig"]*rng.gauss(0,1) for c in self.glyphs} if prm["sig"]>0 else {c:0. for c in self.glyphs}; hist,lines=[],[]
            for li,l in enumerate(p.lines):
                if li>0 and prm["sigw"]>0:
                    for c in lt: lt[c]+=prm["sigw"]*rng.gauss(0,1)
                x=Ln(toks=self.line_n(len(l.toks),"%" if l.para_final else "$",gm,qm,prm,lt,hist,rng),para_final=l.para_final,eligible=l.eligible); x.start=l.start; lines.append(x)
            q=Pg(id=p.id,lines=lines,hand=p.hand,quire=p.quire,section=p.section,lang=p.lang); q.sheet=p.sheet; pages.append(q)
        return Corpus("E3",pages,"eva","G")
def text(c,i):
    o=[f"@text {i}"]; sh=None
    for p in c.pages:
        if p.sheet!=sh: sh=p.sheet; o.append("@sheet "+sh)
        o.append("@page "+p.id); o+=[("P " if l.start else "L ")+" ".join(map(dec,l.toks)) for l in p.lines]
    return o
# ---------- his fitting: same targets, objective, grids, order, start, three passes. Ours: numbers averaged over 4 texts (small sheets), see note
def targets(c):
    t=E3.targets(c,False)
    if len({p.quire for p in c.pages})==1:              # star list is one quire: his "signs unknown to all other quires" needs other quires, so sheets stand in
        sh=SHEET; d=Corpus(c.name,[Pg(id=p.id,lines=p.lines,hand=p.hand,quire=sh[p.id],section=p.section,lang=p.lang) for p in c.pages],"eva","V"); b=T.t7b(d); t["dev_rate"]=b["rate_per_1000"]; t["T7b_rec"]=b["recurrence_share"]
    return {k:(None if v is None or v!=v else float(v)) for k,v in t.items()}
SHEET={}; TR=None; GEN={}
def init(r):
    global TR; TR=read(B/f"give/{r}.learn.txt",r); SHEET.update({p.id:p.sheet for p in TR.pages})
def ev(a):
    prm,seed=a; m=prm["m"]
    if m not in GEN: GEN[m]=Fast(TR,m=m)
    return targets(GEN[m].generate(TR,prm,seed=seed))
def mean(rs): return {k:(float(np.mean([r[k] for r in rs if r[k] is not None])) if any(r[k] is not None for r in rs) else None) for k in rs[0]}
def refit(r,procs,NT=4):
    init(r); vt=targets(TR); print(r,"target",vt,flush=True); prm=dict(E3.START); log=[]; memo={}; t0=time.time()
    with ProcessPoolExecutor(procs,initializer=init,initargs=(r,)) as ex:
        def score(cs):
            key=lambda c:tuple(c[k] for k in E3.ORDER_PARAMS); new=[c for c in cs if key(c) not in memo]; q=list(ex.map(ev,[(c,s) for c in new for s in range(NT)]))
            for i,c in enumerate(new): g=mean(q[i*NT:i*NT+NT]); memo[key(c)]=(E3.objective(g,vt),g)
            return [memo[key(c)] for c in cs]
        pubs={h:score([p])[0] for h,p in PUB.items()}
        for _ in range(3):
            for k in E3.ORDER_PARAMS:
                cs=[dict(prm,**{k:v}) for v in E3.GRIDS[k]]; s=score(cs); i=int(np.argmin([x[0] for x in s])); prm=cs[i]; log.append(dict(param=k,value=prm[k],score=s[i][0]))
            print(r,"pass",prm,round(s[i][0],2),round(time.time()-t0),"s",flush=True)
    json.dump(dict(round=r,params=prm,score=s[i][0],targets=vt,fit_values=s[i][1],published={h:dict(score=x[0],values=x[1]) for h,x in pubs.items()},log=log),open(H/f"e3_refit.{r}.json","w"),indent=1)
PF=json.load(open(RIVAL/"results/mechanism/e3/fits.json")); PUB={"odd":PF["secondary:HGR2"]["params"],"even":PF["primary:HGR2"]["params"]}
HALF={"A1":"odd","B1":"odd","A2":"even","B2":"even"}     # the published fit whose half lies nearest to our learning sheets
def params(r,v): return PUB[HALF[r]] if v=="published" else json.load(open(H/f"e3_refit.{r}.json"))["params"]
def one(a):
    r,v,i,lay=a; init(r); prm=params(r,v); g=Fast(TR,m=prm["m"]); g.learn_lengths(TR); c=g.write(read(lay or B/f"give/{r}.layout.txt",r),prm,7000+i); return text(c,i),g.stat
def write(r,v,n,procs):
    t0=time.time()
    with ProcessPoolExecutor(procs) as ex: q=list(ex.map(one,[(r,v,i,None) for i in range(n)]))
    head=[f"# E3 (HGR2) by Sebastian Beyer, github.com/beyse/voynich, CC0; {'settings as published' if v=='published' else 'settings refitted on the learning sheets with his search'}; round {r}",f"# {params(r,v)}"]
    (R2/f"texts/e3_{v}.{r}.txt").write_text("\n".join(head+sum((x for x,_ in q),[]))+"\n",encoding="utf8",newline="\n"); s=np.sum([x for _,x in q],0); print(r,v,"lines",s[0],"forced",s[1],"tries per line",round(s[2]/s[0]+1,1),round(time.time()-t0),"s",flush=True)
if __name__=="__main__":
    a=sys.argv[1:]
    if a[0]=="refit": refit(a[1],int((a+[3])[2]) if len(a)>2 else 3)
    else: write(a[1],a[2],int(a[3]) if len(a)>3 else 40,int(a[4]) if len(a)>4 else 3)
