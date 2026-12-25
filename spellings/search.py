import os,sys,re,random,math,collections,statistics as st
H=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[os.path.join(H,"..",x) for x in("assumptions","oddwords","lists")]
import controls; from spaces import lines,vlines
from multiprocessing import Pool
N=10000
def save(L):
    s=m=0
    for a in (0,1):
        tr=[l for i,l in enumerate(L) if i//5%2==a]; te=[l for i,l in enumerate(L) if i//5%2!=a]
        u=collections.Counter(x for l in tr for x in l); T=sum(u.values()); V=len(u); q=collections.defaultdict(collections.Counter)
        for l in tr:
            for x,y in zip(l,l[1:]): q[x][y]+=1
        for l in te:
            for x,y in zip(l,l[1:]):
                d=q.get(x); m+=1
                if d: p=(u[y]+.5)/(T+.5*(V+1)); D=len(d); s+=math.log2(((d[y] if y in d else 0)+D*p)/(sum(d.values())+D)/p)
    return s/m
def perms(L,n,seed): r=random.Random(seed); return [[r.sample(range(len(l)),len(l)) for l in L] for _ in range(n)]
def order(L,P): return save(L)-st.mean(save([[l[i] for i in p] for l,p in zip(L,Q)]) for Q in P)
def use(L,f):
    M={w:f(w) or "_" for w in {w for l in L for w in l}}; return [[M[w] for w in l] for l in L]
def rules(L):
    c=collections.Counter(x for l in L for w in l for x in w); n=sum(c.values()); A=[x for x,k in c.most_common() if k>.006*n]; R={}
    for i,a in enumerate(A):
        R["drop "+a]=lambda w,a=a:w.replace(a,""); R["drop first "+a]=lambda w,a=a:w[1:] if w[0]==a else w; R["drop last "+a]=lambda w,a=a:w[:-1] if w[-1]==a else w
        if any(a+a in w for l in L for w in l): R["runs of "+a]=lambda w,a=a:re.sub(re.escape(a)+"+",a,w)
        for b in A[i+1:]: R[f"{b}={a}"]=lambda w,a=a,b=b:w.replace(b,a)
    return R
def search(a):
    name,L,truth=a; A=[l for i,l in enumerate(L) if i//20%2==0]; B=[l for i,l in enumerate(L) if i//20%2]
    PA,PB=perms(A,2,1),perms(B,8,2); a0,b0=order(A,PA),order(B,PB); cur=a0; got=[]; X,Z=A,B
    while len(got)<8:
        best=(cur+.004,None)
        for k,f in rules(X).items():
            v=order(use(X,f),PA)
            if v>best[0]: best=(v,k,f)
        if best[1] is None: break
        cur=best[0]; got.append(best[1]); X,Z=use(X,best[2]),use(Z,best[2])
    return name,a0,cur,b0,order(Z,PB),got,truth
def plant(L,strong,rng):
    c=collections.Counter(x for l in L for w in l for x in w); A=[x for x,_ in c.most_common(12)]; k=rng.sample(A,6 if strong else 3); T=dict(zip(k,"123456"))
    def f(w):
        w="".join(T[x] if x in T and rng.random()<.5 else x for x in w); w=("7" if rng.random()<.4 else "")+w
        return w+("8" if strong and rng.random()<.4 else "")
    return [[f(w) for w in l] for l in L],[frozenset(p) for p in T.items()]+["7"]+(["8"] if strong else [])
def found(got,truth):
    n=0
    for t in truth:
        n+=any((frozenset(g.split("="))==t) if isinstance(t,frozenset) and "=" in g else (isinstance(t,str) and g.startswith("drop") and g.endswith(" "+t)) for g in got)
    return n
if __name__=="__main__":
    J=[]; rng=random.Random(8); W=controls.words
    if "voynich" in sys.argv:
        for t,p in (("ZL","data/raw/zl/ZL3b-n.txt"),("IT","replication/IT2a-n.txt")):
            for h in "123": J.append((f"Voynich scribe {h}, {t}",vlines(p,h),None))
    else:
        for n,f in (("Pliny","data__voynich-units__herbal__pliny_the_elder.naturalis_historia.part.5.books_21-25.tess"),("Italian","data__voynich-units__italian__26166.txt"),("German","lm_german.txt")):
            w=W(f)[:N]; L=[w[i:i+9] for i in range(0,len(w)-9,9)]; J.append((n+", untouched",L,None))
            for s in (0,1): X,tr=plant(L,s,rng); J.append((n+(", strong" if s else ", mild"),X,tr))
    with Pool(5) as pool:
        for n,a0,a1,b0,b1,g,tr in pool.imap(search,J): print(f"{n:22s} search half {a0:+.3f} -> {a1:+.3f} | unseen half {b0:+.3f} -> {b1:+.3f}"+(f" | planted rules found {found(g,tr)}/{len(tr)}" if tr else "")+f" | {g}",flush=True)
