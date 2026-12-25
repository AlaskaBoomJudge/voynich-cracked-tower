"""Own grid test. Lines 1..12 down, 14 steps sideways. Chance: every line slid by its own -4..4 (honest p: the same recipe for real and chance).
A = best single place over all pages; B = sum over pages of each page's best place (each page may have its own pattern); C = general unevenness (sum of z^2 over places, all pages)."""
import sys,random,time
import numpy as np
from collections import Counter
from base import *
D=12;S=14;J=4;U=S+2*J
def grid(p,kind,edges):
    G=[]
    for i,l in enumerate(p["L"]):
        r=[]
        for j,w in enumerate(l):
            bad=(p["top"][i] or j==0 or j==len(l)-1 or j>=p["cut"][i]) if not edges else j>=p["cut"][i]
            r+=[None if bad or "?" in c else c for c in ([w] if kind=="words" else w)]
        G.append(r)
    return G
def ink(p):   # place = share of the line's length, on a 45-place ruler (lines without drawings, not paragraph ends)
    G=[]
    for i,l in enumerate(p["L"]):
        s="".join(l);r=[None]*45
        if p["cut"][i]==len(l) and not p["end"][i] and not p["top"][i] and len(s)>20:
            a=len(l[0]);b=len(s)-len(l[-1])
            for k in range(a,b): r[min(44,int((k+.5)*45/len(s)))]=None if s[k]=="?" else s[k]
        G.append(r)
    return G
def run(P,kind,B,seed,edges=False):
    g=[ink(p) if kind=="ink" else grid(p,kind,edges) for p in P];c=Counter(x for q in g for r in q for x in r if x);n=sum(c.values())
    w={a:min(n/k,100 if kind!="words" else 500) for a,k in c.items()};code={a:i+1 for i,a in enumerate(c)};wt=np.array([0]+[w[a] for a in c],float);base=sum(w[a]*(c[a]/n)**2 for a in c)
    r=np.random.default_rng(seed);tot=np.zeros((B+1,D,2*S+1));PB=np.zeros(B+1)
    for q in g:
        N=len(q);M=max(map(len,q))+2*U;X=np.zeros((N,M),int)
        for i,l in enumerate(q): X[i,U:U+len(l)]=[code.get(a,0) for a in l]
        off=r.integers(-J,J+1,(B+1,N));off[0]=0;m=np.zeros((B+1,D,2*S+1))
        for d in range(1,min(D,N-1)+1):
            K=np.zeros((N-d,2*U+1))
            for u in range(-U,U+1):
                a=X[:N-d,max(0,-u):M-max(0,u)];b=X[d:,max(0,u):M-max(0,-u)];K[:,u+U]=((a==b)*wt[a]-base*((a>0)&(b>0))).sum(1)
            sh=off[:,d:]-off[:,:-d]
            for k,s in enumerate(range(-S,S+1)): m[:,d-1,k]=K[np.arange(N-d)[None],s+sh+U].sum(1)
        tot+=m;mu=m[1:].mean(0);sd=m[1:].std(0)+1e-6;z=(m-mu)/sd;PB+=z[:,:min(D,N-1)].max((1,2))
    z=(tot-tot[1:].mean(0))/(tot[1:].std(0)+1e-9);A=z.max((1,2));C=(z**2).sum((1,2));i=np.unravel_index(z[0].argmax(),z[0].shape)
    pv=lambda a:(a>=a[0]).sum()/(B+1)
    return f"A z {A[0]:.2f} p {pv(A):.3f} at {i[0]+1} down {i[1]-S:+d} | B p {pv(PB):.3f} z {(PB[0]-PB[1:].mean())/PB[1:].std():+.1f} | C p {pv(C):.3f} z {(C[0]-C[1:].mean())/C[1:].std():+.1f}"
def tile(P,q,r,own):
    o=[]
    for p in P:
        h,wd=(r.randint(3,8),r.randint(6,14)) if own else (5,11);al=[c for l in p["L"] for w in l for c in w];T=[[r.choice(al) for _ in range(wd)] for _ in range(h)];L=[]
        for i,l in enumerate(p["L"]):
            k=0;n=[]
            for w in l: n.append("".join(T[i%h][(k+a)%wd] if r.random()<q else c for a,c in enumerate(w)));k+=len(w)
            L.append(n)
        o.append({**p,"L":L})
    return o
if __name__=="__main__":
    t=time.time();r=random.Random(4);say=lambda n,P,k,B=500,e=False:print(f"{n:42s} {k:6s} {run(P,k,B,1,e)}  ({time.time()-t:.0f}s)",flush=True)
    if sys.argv[1]=="practice":
        for h in "13":
            V=voy("ZL",h)
            for q,own in((.05,0),(.1,0),(.15,0),(.1,1),(.15,1),(.2,1)): say(f"scribe {h} fake tile {q:.0%} own size {own}",tile(swap(V,r),q,r,own),"signs")
            for i in range(6):
                F_=swap(V,r)
                for k in("signs","words","ink"): say(f"scribe {h} fake #{i}",F_,k)
        for f in("german_clean","latin_clean","italian_clean","selfcopy_1"):
            for k in("signs","words"): say(f,text(f"recut/texts/{f}.txt"),k)
    else:
        for h in("1","2","3","23"):
            for f in("ZL","IT"):
                for k in("signs","words","ink"): say(f"{f} scribe {h}",voy(f,h),k,1000)
                say(f"{f} scribe {h}, edges and tops kept",voy(f,h),"signs",1000,True)
