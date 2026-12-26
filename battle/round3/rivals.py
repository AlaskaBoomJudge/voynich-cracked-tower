"""Adapters. Programs in data/raw/rivals are used unedited except where said. rivals.py fit | write | time
Line maker (adourish/voynich, MIT): learns from give/<m>.learn.txt, fills give/<m>.layout.txt. Fit = the author's own search and loss on the learning sheets.
Chained grille (lingengyuan/voynich-bench, MIT): OUR changes, made in memory by exact text replacement: real line lengths instead of 8 words, one section, numbers passed in."""
# Corrected 2026-12-26: fit_g used "within 1" where the author asks for "at least 3" at line edges (found by our own check, see referee/REPORT.md). Also: with one section the shared word list comes from that style alone.
import sys,json,ast,math,random,re,time,types; from pathlib import Path; from types import SimpleNamespace as NS; from collections import Counter; from concurrent.futures import ProcessPoolExecutor
sys.dont_write_bytecode=True
H=Path(__file__).resolve().parent; B=H.parent; ROOT=B.parent; RV=ROOT/"data/raw/rivals"; LM=RV/"linemaker"; GR=RV/"grille/src"
import numpy as np
MM=("A1","A2","B1","B2"); SIGN=re.compile(r"\{[^}]*\}|@\d+;?"); ENC={}; DEC={}
def enc(w):
    def f(m):
        g=m.group()
        if g not in ENC: c=chr(0xE000+len(ENC)); ENC[g]=c; DEC[c]=g
        return ENC[g]
    return SIGN.sub(f,w)
dec=lambda w:"".join(DEC.get(c,c) for c in w)
def read(p):
    P=[];sh=None
    for l in open(p,encoding="utf8"):
        l=l.rstrip("\n"); k,_,v=l.partition(" ")
        if k=="@sheet": sh=v
        elif k=="@page": P.append(NS(name=v,sheet=sh,lines=[]))
        elif k in("P","L"): P[-1].lines.append(NS(kind="P0",starts_paragraph=k=="P",words=[enc(w) for w in v.replace("."," ").split()]))
    return P
def dump(path,texts,lay,head):
    o=["# "+head]
    for n,t in enumerate(texts):
        o.append(f"@text {n}"); last=None
        for p,L in zip(lay,t):
            if p.sheet!=last: o.append("@sheet "+p.sheet); last=p.sheet
            o.append("@page "+p.name)
            for a,l in zip(p.lines,L): assert len(l)==len(a.words) and all(l); o.append(("P " if a.starts_paragraph else "L ")+" ".join(dec(w) for w in l))
    path.write_text("\n".join(o)+"\n",encoding="utf8")
def pick(path,names,env):
    """only the named functions and constants of a file, unedited (the rest of that file wants the author's data folder)"""
    T=ast.parse(path.read_text(encoding="utf8")); keep=[n for n in T.body if (isinstance(n,(ast.FunctionDef,)) and n.name in names) or (isinstance(n,ast.Assign) and any(getattr(t,"id","") in names for t in n.targets))]
    exec(compile(ast.Module(keep,[]),str(path),"exec"),env); return env
# ---------- line maker
sys.path.insert(0,str(LM/"src"))
import measures as ME, line_make,line_make2,line_make3,line_make4; from loader import glyphs
V=pick(LM/"src/verbose_run.py",{"FITS","SCALE","quick_text","loss"},dict(np=np)); R=pick(LM/"src/line_run.py",{"draw","near","draw2","near2","draw3","near3","draw4","near4","TOPS","TOPS3","TOPS4","EXTRA_SCALE"},{})
MAK={1:(line_make,"draw","near",160,80),2:(line_make2,"draw2","near2",300,150),3:(line_make3,"draw3","near3",700,500),4:(line_make4,"draw4","near4",500,400)}
def fit_line(a):
    m,v=a; mod,dr,nr,D,N=MAK[v]; pg=read(B/f"give/{m}.learn.txt"); L=mod.learn(pg); real=[[l.words for l in p.lines] for p in pg]; q=lambda t:V["quick_text"](ME.from_words(t,glyphs)); tg=q(real); ex=mod.reuse(real) if v>2 else None; rng=random.Random(20261229); T=[]; t0=time.time()
    def one(s,i):
        t=mod.make(s,L,L["shape"],seed=1000+i); g=q(t); l=V["loss"](g,tg,"wide")
        if ex: r=mod.reuse(t); l+=sum(((r[k]-ex[k])/R["EXTRA_SCALE"][k])**2 for k in ex)
        T.append((l,i,s))
    for i in range(D): one(R[dr](rng),i)
    for i in range(N): b=sorted(T,key=lambda x:x[0])[:10]; one(R[nr](b[i%10][2],rng),D+i)
    b=min(T,key=lambda x:x[0]); return m,v,dict(setting=b[2],loss=b[0],seconds=round(time.time()-t0))
# ---------- grille
def grille():
    src=(GR/"voynich_bench/generators.py").read_text(encoding="utf8"); a=src.index("def gen_chained_markov_grille("); z=src.index("ALL_GENERATORS",a); f=src[a:z]
    def rep(x,y,n=1):
        nonlocal f; assert f.count(x)==n,(x,f.count(x)); f=f.replace(x,y)
    rep("    seed: int = 42,\n)","    seed: int = 42,\n    P=None, LP=None, LN=None,\n)"); rep("n_sections = 2","n_sections = 1")
    for k in ("zipf_s","chain_prob","copy_prob","mutate_prob","exact_rep_prob","suppress_p","novel_rate","line_start_p_prob","line_end_m_prob"): f,n=re.subn(rf"(?m)^    {k} = [\d.]+$",f'    {k} = P["{k}"]',f); assert n==1,k
    for k in ("pw","cw","sw"): f,n=re.subn(rf"(?s)    sec_base_{k} = \[\n.*?\n    \]\n",f'    sec_base_{k} = [P["{k}"], P["{k}"]]\n',f); assert n==1,k
    for k in ("lex_lp","nov_lp"): f,n=re.subn(rf"(?m)^    {k} = \[.*\]$",f'    {k} = P["{k}"]',f); assert n==1,k
    rep("pos_in_line = t % wpl","pos_in_line = LP[t]"); rep("pos_in_line == wpl - 1","pos_in_line == LN[t] - 1"); rep("return words, _chunk_lines(words, wpl)","return words")
    env=pick(GR/"voynich_bench/generators.py",{"_CHAIN_PREFIX_GROUPS","_CHAIN_PREFIXES","_CHAIN_CORES","_CHAIN_MEDIALS","_CHAIN_SUFFIXES","_CHAIN_SHORT_WORDS","_CHAIN_END_TO_GROUP"},dict(np=np))
    T=ast.parse(src)
    for n in T.body:
        if isinstance(n,ast.AnnAssign) and n.target.id.startswith("_CHAIN"): exec(compile(ast.Module([n],[]),"g","exec"),env)
    env.update(TARGET_WORDS=38982,DEFAULT_WORDS_PER_LINE=8); exec(compile("from __future__ import annotations\n"+f,"grille","exec"),env); return env,f
G,_=grille(); PC,CC,MC,SC=(G["_CHAIN_"+k] for k in ("PREFIXES","CORES","MEDIALS","SUFFIXES"))
def published(style):
    s=(GR/"voynich_bench/generators.py").read_text(encoding="utf8"); s=s[s.index("def gen_chained_markov_grille("):]; o={}
    for k in ("zipf_s","chain_prob","copy_prob","mutate_prob","exact_rep_prob","suppress_p","novel_rate","line_start_p_prob","line_end_m_prob"): o[k]=float(re.search(rf"(?m)^    {k} = ([\d.]+)$",s)[1])
    for k in ("pw","cw","sw"): o[k]=[json.loads(x) for x in re.findall(r"np\.array\((\[.*?\])\)",re.search(rf"(?s)sec_base_{k} = \[\n(.*?)\n    \]\n",s)[1])]["AB".index(style)]
    for k in ("lex_lp","nov_lp"): o[k]=json.loads(re.search(rf"(?m)^    {k} = (\[.*\])$",s)[1])
    return o
def spots(pg): n=[len(l.words) for p in pg for l in p.lines]; return sum(n),[i for k in n for i in range(k)],[k for k in n for _ in range(k)]
def run_g(P,pg,seed):
    n,LP,LN=spots(pg); P={k:np.array(v)/np.sum(v) if k in("pw","cw","sw") else v for k,v in P.items()}; P["lex_lp"]=list(np.array(P["lex_lp"])/sum(P["lex_lp"])); P["nov_lp"]=list(np.array(P["nov_lp"])/sum(P["nov_lp"])); w=iter(G["gen_chained_markov_grille"](n,seed,P,LP,LN)); return [[[next(w) for _ in l.words] for l in p.lines] for p in pg]
def parts(words,it=30):
    """how often each word part is used in real words: every way to cut a word counts by its odds (EM), middle part taken 35% of the time as the author does"""
    c=Counter(words); w=[np.full(len(x),1/len(x)) for x in (PC,CC,SC)]; cuts={}
    for x in c:
        o=[(i,j,k,.65 if m is None else .35/len(MC)) for i,p in enumerate(PC) if x.startswith(p) for j,q in enumerate(CC) if x.startswith(q,len(p)) for m in [None]+MC for k,s in enumerate(SC) if p+q+(m or "")+s==x]
        if o: cuts[x]=o
    for _ in range(it):
        n=[np.full(len(x),.5) for x in (PC,CC,SC)]
        for x,o in cuts.items():
            z=[w[0][i]*w[1][j]*w[2][k]*q for i,j,k,q in o]; t=sum(z)
            for (i,j,k,_),v in zip(o,z): v*=c[x]/t; n[0][i]+=v; n[1][j]+=v; n[2][k]+=v
        w=[x/x.sum() for x in n]
    return [list(map(float,x)) for x in w],sum(c[x] for x in cuts)/len(words)
sys.path.insert(0,str(GR)); _pk=types.ModuleType("voynich_bench"); _pk.__path__=[str(GR/"voynich_bench")]; sys.modules["voynich_bench"]=_pk
import importlib; GM=importlib.import_module("voynich_bench.metrics")
def fit_g(m,tries=400):
    pg=read(B/f"give/{m}.learn.txt"); L=[[re.sub("[^a-z]","",dec(w)) or "o" for w in l.words] for p in pg for l in p.lines]; W=[w for l in L for w in l]; (pw,cw,sw),cov=parts(W); hist=lambda x:[(sum(min(len(w),9)==k for w in x)+1)/(len(x)+9) for k in range(1,10)]
    base=dict(published(m[0]),pw=pw,cw=cw,sw=sw,lex_lp=hist(W),nov_lp=hist(set(W))); inn=[w for l in L for w in l[1:-1]]; r=lambda f,x:sum(map(f,x))/max(1,len(x)); base["line_start_p_prob"]=max(0,r(lambda w:w[0]=="p",[l[0] for l in L])-r(lambda w:w[0]=="p",inn)); base["line_end_m_prob"]=max(0,r(lambda w:w[-1]=="m",[l[-1] for l in L if len(l)>1])-r(lambda w:w[-1]=="m",inn))
    tol=dict(GM.V2_TOLERANCES); me=lambda X:GM.compute_all_metrics([w for l in X for w in l],X); tg=me(L); rng=random.Random(1); T=[]; t0=time.time()
    top=dict(zipf_s=(.6,2),chain_prob=(0,1),copy_prob=(0,.3),mutate_prob=(.3,1),exact_rep_prob=(0,.05),suppress_p=(0,1),novel_rate=(0,.8))
    for i in range(tries):
        if i==0: s={k:base[k] for k in top}
        elif i<tries*2//3: s={k:rng.uniform(*v) for k,v in top.items()}
        else: s=dict(sorted(T,key=lambda x:x[0])[i%10][1]); k=rng.choice(list(top)); a,z=top[k]; s[k]=min(z,max(a,s[k]+rng.gauss(0,.12*(z-a))))
        t=[l for p in run_g({**base,**s},pg,1000+i) for l in p]; T.append((GM.score_against_voynich(me(t),tg,tol)["z_distance"],s))
    b=min(T,key=lambda x:x[0]); return m,"grille",dict(setting={**base,**b[1]},loss=b[0],published_rates_loss=T[0][0],words_it_can_build=cov,seconds=round(time.time()-t0))
def fj(a): return fit_g(a[0]) if a[1]=="g" else fit_line(a)
# ---------- writing
NAMES={"line2":2,"line1":1,"line3":3,"line4":4,"line2_pub":2}
def wj(a):
    i,m=a; F=json.load(open(H/"fits.json")); pg=read(B/f"give/{m}.learn.txt"); lay=read(B/f"give/{m}.layout.txt"); assert not {p.name for p in pg}&{p.name for p in lay}
    if i in NAMES:
        v=NAMES[i]; mod=MAK[v][0]; s=json.load(open(LM/f"results/line{v}_fit_B.json"))["best"]["setting"] if i=="line2_pub" else F[f"{m}.{v}"]["setting"]; L=mod.learn(pg); sh=[[(l.starts_paragraph,len(l.words)) for l in p.lines] for p in lay]; X=[mod.make(s,L,sh,seed=5000+n) for n in range(40)]
    else: P=published(m[0]) if i=="grille_pub" else F[f"{m}.grille"]["setting"]; X=[run_g(P,lay,5000+n) for n in range(40)]
    (H/"texts").mkdir(exist_ok=True); dump(H/f"texts/{i}.{m}.txt",X,lay,f"{i}, match {m}"); return i,m,len(X)," / ".join(" ".join(dec(w) for w in l) for l in X[0][0][:3])
if __name__=="__main__":
    if sys.argv[1]=="fit":
        F={}
        with ProcessPoolExecutor(6) as p:
            for m,v,o in p.map(fj,[(m,v) for v in (4,3,2,1,"g") for m in MM]): F[f"{m}.{v}"]=o; print(m,v,{k:round(x,3) for k,x in o.items() if k!="setting"},{k:round(x,3) for k,x in o["setting"].items() if not isinstance(x,list)},flush=True)
        json.dump(F,open(H/"fits.json","w"),indent=1)
    if sys.argv[1]=="write":
        with ProcessPoolExecutor(6) as p:
            for o in p.map(wj,[(i,m) for i in list(NAMES)+["grille","grille_pub"] for m in MM]): print(*o,flush=True)
