"""Descriptive only: the user's two pages against equally short pieces of other texts."""
import os,sys,re,random,math,collections,statistics as st
H=os.path.dirname(os.path.abspath(__file__)); R=os.path.dirname(os.path.dirname(H)); os.chdir(R)
sys.path[:0]=[os.path.join(R,"handmade"),os.path.join(R,"assumptions"),os.path.join(R,"oddwords"),os.path.join(R,"lists")]
import importlib.util
s=importlib.util.spec_from_file_location("hm",os.path.join(R,"handmade/run.py")); hm=importlib.util.module_from_spec(s); s.loader.exec_module(hm)
import controls; from spaces import vlines
def rd(f): return [[c for c in map(hm.cl,l.split()) if c] for l in open(os.path.join(H,f),encoding="utf-8") if not l.startswith("#")]
def ent(c): n=sum(c.values()); return -sum(v/n*math.log2(v/n) for v in c.values())
def sim(a,b):
    d=list(range(len(b)+1))
    for i,x in enumerate(a,1):
        p,d[0]=d[0],i
        for j,y in enumerate(b,1): p,d[j]=d[j],min(d[j]+1,d[j-1]+1,p+(x!=y))
    return 1-d[-1]/max(len(a),len(b))
def f(L):
    W=[w for l in L for w in l]; rng=random.Random(3); n=len(W)
    u=collections.Counter(x for w in W for x in w); b=collections.Counter(p for w in W for p in zip("^"+w,w+"$")); a=collections.Counter(x for w in W for x in "^"+w)
    near=lambda V:st.mean(sim(V[i],V[i+k]) for k in (1,2,3) for i in range(n-k)); far=st.mean(near(rng.sample(W,n)) for _ in range(40))
    dbl=lambda V:sum(x==y for x,y in zip(V,V[1:])); ed=st.mean(dbl(rng.sample(W,n)) for _ in range(300))
    pos=collections.defaultdict(collections.Counter)
    for w in W:
        for i,x in enumerate(w): pos["one" if len(w)==1 else "first" if i==0 else "last" if i==len(w)-1 else "mid"][x]+=1
    t=sum(u.values()); place=ent(u)-sum(sum(c.values())/t*ent(c) for c in pos.values())
    h=n//2; return dict(n=n,signs=len(u),distinct=len(set(W))/n,length=st.mean(map(len,W)),h2=(ent(b)-ent(a))/ent(u),place=place,near=near(W)-far,doubled=dbl(W),doubled_exp=ed,len_change=st.mean(map(len,W[h:]))-st.mean(map(len,W[:h])))
def cut(L,m):
    O=[];c=[]
    for l in L:
        c.append(l)
        if sum(map(len,c))>=m: O.append(c); c=[]
    return O
K=["n","signs","distinct","length","h2","place","near","doubled","doubled_exp","len_change"]
def show(n,U):
    F=[f(L) for L in U]; print(f"{n:28s} ({len(F):3d}) "+"  ".join((f"{k} {F[0][k]:.3g}" if len(F)==1 else f"{k} {st.median(x[k] for x in F):.2f} [{sorted(x[k] for x in F)[len(F)//10]:.2f},{sorted(x[k] for x in F)[-1-len(F)//10]:.2f}]") for k in K),flush=True)
show("USER page 1, symbols",[rd("page1_symbols.txt")]); show("USER page 2, Latin",[rd("page2_latin.txt")])
show("38 study volunteers, cut",[p for L in hm.hand().values() for p in cut([[w for w,_ in r if w] for _,r in L],108)][::3])
for h in "123": show(f"Voynich scribe {h}",cut([l for l in vlines("data/raw/zl/ZL3b-n.txt",h) if l],108)[::3])
for n,p in (("Pliny","data__voynich-units__herbal__pliny_the_elder.naturalis_historia.part.5.books_21-25.tess"),("German","lm_german.txt")):
    w=controls.words(p)[:9000]; show(n,cut([w[i:i+6] for i in range(0,len(w),6)],108)[::3])
