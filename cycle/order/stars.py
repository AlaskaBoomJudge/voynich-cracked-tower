import os; os.environ["OPENBLAS_NUM_THREADS"]="4"
import sys,json,time
from lib import *
from multiprocessing import Pool
def setup(ed,drop=None):
    o=[]; k=0
    for p in load(ed):
        m=re.match(r"f(\d+)(.)",p["n"])
        if not m or not 103<=int(m[1])<=116 or p["n"]=="f116v": continue
        f=int(m[1]); cur=None
        for t,w,top,end in p["it"]:
            if t[0]!="P": continue
            if top or cur is None: k+=1; cur=dict(k=k,p=p["n"],leaf=f,half="a" if f<109 else "b",s=p["m"].get("B","?"),w=[],ls=0); o.append(cur)
            cur["w"]+=w[1:-1]; cur["ls"]+=1   # first lines kept: paragraphs are 3 lines or so; first and last word of the line dropped
    return [x for x in o if len(x["w"])>=8 and x["s"]!=drop]
def post(names):
    B={T:[i for i,n in enumerate(names) if n[0]==T and n[1]=="block"] for T in(7,12,30)}; rest=[i for i,n in enumerate(names) if n[1]!="block"]
    def f(M):
        out=[M[:,rest]]
        for T,ix in B.items(): out.append(sum(M[:,[i for i in ix if names[i][2]==h]].max(1) for h in "ab")[:,None])
        return np.concatenate(out,1)
    return f,[names[i][:2] for i in rest]+[(T,"block") for T in B]
def design(pg):
    v=lambda k:[p[k] for p in pg]; k=np.array(v("k")); d=lag(k); nu=[eq(v("p")),eq(v("leaf")),eq(v("s"))]+[np.exp(-d/t) for t in(3,10,30)]; L=[]
    for T in(7,12,30):
        L+=[((T,"same"),None,((d%T==0)&(d>0)).astype(float)),((T,"smooth"),None,np.cos(2*np.pi*d/T))]
        for h in "ab":
            for o in range(T): L.append(((T,"block",h,o),h,eq((k+o)//T)*(d<T)))
    return Design(["x"]*len(pg),v("half"),nu,L,[len(p["w"]) for p in pg])
pg=setup("ZL"); D=design(pg); PF,NM=post(D.names); U=[p["w"] for p in pg]; g=["x"]*len(pg); N=np.array([len(u) for u in U]); n=len(pg); K=np.array([p["k"] for p in pg]); hf=np.array([p["half"] for p in pg])
X,Xa,Xb,_,_=feats(U); D.fit(X,Xa,Xb); TH={k:v.copy() for k,v in D.th.items()}; st=stock(U,g); TOT=np.array([TH[h].sum()/8 for h in hf]); BK,CP=books()
def nuis(rng):
    u=np.zeros((n,8))
    for h in "ab":
        m=np.flatnonzero(hf==h); th=TH[h]/TH[h].sum(); Q=sum(t*k[np.ix_(m,m)] for t,k in zip(th,D.nuis))+(th[-1]+1e-9)*np.eye(len(m)); e,V=np.linalg.eigh(Q); u[m]=(V*np.sqrt(np.clip(e,0,None)))@rng.standard_normal((len(m),8))
    return u
def shuffled():
    pass
def make(kind,rng):
    k=kind.split(); s=np.sqrt(TOT)[:,None]; un=lambda a:a/np.sqrt((a**2).mean())
    if k[0]=="cycle":
        T,c,how,move=int(k[1]),float(k[2])/100,k[3],k[4]; x=K-K.min()+int(rng.integers(T))
        if how=="shuffled":  # sheets written in another order, paragraphs of a page stay together
            P=list(dict.fromkeys(p["p"] for p in pg)); L=defaultdict(list); [L[p["s"]+p["half"]].append(p["p"]) for p in pg if p["p"] not in L[p["s"]+p["half"]]]; S=list(L); o=[q for j in rng.permutation(len(S)) for q in L[S[j]]]; x=x.copy(); r=0
            for q in o:
                for i in range(n):
                    if pg[i]["p"]==q: x[i]=r; r+=1
        ph=np.cumsum(rng.integers(0,3,x.max()+1))[x] if move=="irregular" else x
        sh=rng.integers(3)
        if sh==0: A=rng.standard_normal((T,8)); y=un(A-A.mean(0))[ph%T]
        elif sh==1: a,b=un(rng.standard_normal(8)),un(rng.standard_normal(8)); t=2*np.pi*ph/T; y=np.cos(t)[:,None]*a+np.sin(t)[:,None]*b
        else: A=rng.standard_normal((x.max()//T+3,8)); y=un(A)[ph//T]
        u=s*(np.sqrt(c)*y+np.sqrt(1-c)*nuis(rng))
    elif kind=="fitted levels": u=s*nuis(rng)
    elif kind=="straight drift": u=1.5*s*((K-K.mean())/K.std())[:,None]*un(rng.standard_normal((1,8)))
    elif kind=="wandering": w=np.cumsum(rng.standard_normal((K.max()+1,8)),0)[K]; w-=w.mean(0); u=1.5*s*w/w.std(0)
    elif kind=="page random": P=[p["p"] for p in pg]; A={q:rng.standard_normal(8) for q in set(P)}; u=s*np.array([A[q] for q in P])
    elif kind=="two styles":
        a=np.clip((K-K.min())/np.ptp(K)+.25*rng.standard_normal(n),0,1) if rng.random()<.5 else rng.random(n); u=s*2.5*(a-a.mean())[:,None]*un(rng.standard_normal((1,8)))
    elif kind=="real books": return pour(BK[list(BK)[rng.integers(len(BK))]],N,rng)
    elif kind=="copy text": return pour(CP[list(CP)[rng.integers(len(CP))]],N,rng)
    elif kind=="letter chain": return pour(chain(U,rng,int(N.sum())+5),N,rng)
    return draw(rng,st,g,N,u)
def job(a):
    kind,s=a; rng=np.random.default_rng([s]+[ord(c) for c in kind]); p,z,_=D.test(make(kind,rng),rng,500,PF); b=int(z.argmax()); return kind,p,"/".join(map(str,NM[b])),float(z[b])
CTRL=["fitted levels","straight drift","wandering","page random","two styles","real books","copy text","letter chain"]
PL=[f"cycle {T} {c} book regular" for c in(100,50,25) for T in(7,12,30)]+[f"cycle {T} 100 shuffled regular" for T in(7,12,30)]+[f"cycle {T} 100 book irregular" for T in(7,12,30)]
if __name__=="__main__":
    print(n,"paragraphs, words",N.sum(),"median",np.median(N)); print({k:v.round(3) for k,v in TH.items()}); R=int(sys.argv[1]); out=sys.argv[2]; res=defaultdict(list); f=open(out,"w",encoding="utf8"); t=time.time()
    with Pool(2) as P:
        for k,p,b,z in P.imap(job,[(k,s) for k in CTRL+PL for s in range(R*2 if k in CTRL else R)]):
            res[k].append((p,b,z))
            if len(res[k])==(R*2 if k in CTRL else R): q=np.array([x[0] for x in res[k]]); print(f"{k:32s} p<=.05 {np.mean(q<=.05):.2f}  p<=.01 {np.mean(q<=.01):.2f}  largest look: {Counter(x[1] for x in res[k]).most_common(3)}  {time.time()-t:.0f}s",file=f,flush=True)
    json.dump(res,open(out.replace(".txt",".json"),"w"))
