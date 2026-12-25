import os; os.environ["OPENBLAS_NUM_THREADS"]="4"
import sys,json,time
from pages import *
from multiprocessing import Pool
pg=setup("ZL"); D=design(pg); U=[p["w"] for p in pg]; g=[p["g"] for p in pg]; N=np.array([len(u) for u in U]); n=len(pg); pos=np.array([p["pos"] for p in pg]); hh=np.array([p["h"] for p in pg])
X,Xa,Xb,_,_=feats(U); D.fit(X,Xa,Xb); TH={k:v.copy() for k,v in D.th.items()}; TOT=np.array([TH[h].sum()/8 for h in hh]); st=stock(U,g); BK,CP=books()
def nuis(rng):
    """settings with the fitted leaf, sheet, quire, fading, page parts; variance 1 a direction"""
    u=np.zeros((n,8))
    for h in "123":
        m=np.flatnonzero(hh==h); th=TH[h]/TH[h].sum(); K=sum(t*k[np.ix_(m,m)] for t,k in zip(th,D.nuis))+(th[-1]+1e-9)*np.eye(len(m)); e,V=np.linalg.eigh(K); u[m]=(V*np.sqrt(np.clip(e,0,None)))@rng.standard_normal((len(m),8))
    return u
def truepos(rng,how):
    if how=="book": return pos
    slot=defaultdict(list)
    for i,p in enumerate(pg): slot[p["q"]+p["b"]].append(i)
    out=pos.copy(); S=list(slot)
    qs=defaultdict(list); [qs[s[0] if how=="quire" else "x"].append(s) for s in S]
    for v in qs.values():
        for s,t in zip(v,[v[k] for k in rng.permutation(len(v))]):
            for k,i in enumerate(slot[s]): out[i]=pos[slot[t][k]] if k<len(slot[t]) else pos[slot[t][-1]]+k
    return out
def cyc(rng,T,x,move):
    x=x-x.min()
    if move=="irregular": ph=np.cumsum(rng.integers(0,3,x.max()+1))[x]
    elif move=="five": ph=5*x
    else: ph=x
    if rng.random()<.5: A=rng.standard_normal((T,8)); A-=A.mean(0); A/=np.sqrt((A**2).mean()); return A[ph%T]
    a,b=rng.standard_normal((2,8)); a/=np.sqrt((a**2).mean()); b/=np.sqrt((b**2).mean()); t=2*np.pi*ph/T; return np.cos(t)[:,None]*a+np.sin(t)[:,None]*b
def make(kind,rng):
    k=kind.split(); s=np.sqrt(TOT)[:,None]
    if k[0]=="cycle": T,c,how,move=int(k[1]),float(k[2])/100,k[3],k[4]; C=np.full(n,c); C[~np.isin(hh,list(how[4:]))]=0 if how[:4]=="only" else C[~np.isin(hh,list(how[4:]))]; C=C[:,None]; u=s*(np.sqrt(C)*cyc(rng,T,truepos(rng,"book" if how[:4]=="only" else how),move)+np.sqrt(1-C)*nuis(rng))
    elif kind=="fitted levels": u=s*nuis(rng)
    elif kind=="straight drift": u=1.5*s*((pos-pos.mean())/pos.std())[:,None]*(lambda a:a/np.sqrt((a**2).mean()))(rng.standard_normal((1,8)))
    elif kind=="wandering": w=np.cumsum(rng.standard_normal((pos.max()+1,8)),0)[pos]; w-=w.mean(0); u=1.5*s*w/w.std(0)
    elif kind=="page random": u=s*rng.standard_normal((n,8))
    elif kind=="two styles":
        a=np.clip((pos-pos.min())/np.ptp(pos)+.25*rng.standard_normal(n),0,1) if rng.random()<.5 else rng.random(n); v=rng.standard_normal(8); v*=1/np.sqrt((v**2).mean()); return draw2(rng,a,v)
    elif kind=="real books": b=BK[list(BK)[rng.integers(len(BK))]]; return per(b,rng)
    elif kind=="copy text": b=CP[list(CP)[rng.integers(len(CP))]]; return per(b,rng)
    elif kind=="letter chain": return pour(chain(U,rng,int(N.sum())+5),N,rng)
    return draw(rng,st,g,N,u)
def draw2(rng,a,v):
    V,Y,S=st; o=[]
    for i,k in enumerate(N):
        p=S[g[i]]; q=p*np.exp(.8*Y@v); q/=q.sum(); r=(1-a[i])*p+a[i]*q; o.append([V[j] for j in rng.choice(len(V),int(k),p=r/r.sum())])
    return o
def per(b,rng):
    if len(b)>N.sum(): return pour(b,N,rng)
    o=[None]*n  # short source: each scribe's pages poured apart
    for h in "123":
        m=np.flatnonzero(hh==h); q=b if len(b)>N[m].sum() else b*2
        for i,u in zip(m,pour(q,N[m],rng)): o[i]=u
    return o
def job(a):
    kind,s=a; rng=np.random.default_rng([s]+[ord(c) for c in kind]); p,z,_=D.test(make(kind,rng),rng,500); b=int(z.argmax()); return kind,p,"/".join(map(str,D.names[b])),float(z[b])
CTRL=["fitted levels","straight drift","wandering","page random","two styles","real books","copy text","letter chain"]
PL=[f"cycle {T} {c} book regular" for c in(100,50,25,10) for T in(7,12,28)]+["cycle 12 100 quire regular","cycle 28 100 quire regular","cycle 12 100 all regular","cycle 28 100 all regular","cycle 12 100 book five","cycle 12 100 book irregular","cycle 28 100 book irregular"]
if __name__=="__main__":
    R=int(sys.argv[1]); out=sys.argv[2]; res=defaultdict(list); f=open(out,"w",encoding="utf8"); t=time.time()
    with Pool(2) as P:
        for k,p,b,z in P.imap(job,[(k,s) for k in CTRL+PL for s in range(R*2 if k in CTRL else R)]):
            res[k].append((p,b,z))
            if len(res[k])==(R*2 if k in CTRL else R): q=np.array([x[0] for x in res[k]]); print(f"{k:32s} p<=.05 {np.mean(q<=.05):.2f}  p<=.01 {np.mean(q<=.01):.2f}  largest look: {Counter(x[1] for x in res[k]).most_common(3)}  {time.time()-t:.0f}s",file=f,flush=True)
    json.dump(res,open(out.replace(".txt",".json"),"w"))
