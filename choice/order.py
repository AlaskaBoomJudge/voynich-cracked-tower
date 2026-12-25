"""Steps 3 and 4. order.py SRC JOB SEED0 N  -> choice/ord/*.npy ; JOB = real | null | fresh | drift | A,A1,B @ strength"""
from model import *
import time
LAT=None
def stats(x,p):
    """x symbols, p model odds (T x K), in book order -> named measures"""
    T,K=p.shape; O=np.eye(K,dtype=np.float32)[x]; p=p.astype(np.float32); sd=np.sqrt((p*(1-p)).mean(0)+1e-3); R=(O-p)/sd; o={}
    E=np.array([(R[:-k]*R[k:]).sum()/np.sqrt(T-k) for k in range(2,21)]); o["echo largest"]=np.abs(E).max(); o["echo total"]=(E**2).sum()
    F=(np.abs(np.fft.rfft(R,axis=0))**2).sum(1)/T; o["beat"]=F[5:].max()
    M=(O@O.T); Q=p@p.T
    m=M.copy(); q=Q.copy(); LQ=-np.log2(Q+1e-9)
    # longest weighted matching run along diagonals
    run=np.zeros(T,np.float32); best=0.
    for i in range(1,T):
        run=np.concatenate([[0],run[:-1]]); run[:i]=(run[:i]+LQ[i,:i])*M[i,:i]; run[i:]=0; b=run[:i].max(); best=max(best,b)
    o["longest repeat"]=best
    for n in range(2,6):
        m=m[:-1,:-1]*M[n-1:,n-1:]; q=q[:-1,:-1]*Q[n-1:,n-1:]; J=lambda a,lo: (float(a.sum(dtype=np.float64))-float(np.trace(a))-2*sum(float(np.trace(a,d)) for d in range(1,lo)))/2
        if n>=3: qs=J(q,n); o[f"repeats of {n}"]=(J(m,n)-qs)/np.sqrt(qs)
        if n in (2,3,5):
            e=[]
            for f in range(n): qs=J(q[f::n,f::n],1); e.append((J(m[f::n,f::n],1)-qs)/np.sqrt(qs))
            e=np.array(e); o[f"blocks of {n}, best start"]=e.max(); o[f"blocks of {n}, best minus rest"]=e.max()-(e.sum()-e.max())/(n-1)
    X=x.tolist(); P=p.tolist()
    for c in (1,2,3,4):
        N={}; g=0.
        for t in range(c,T):
            h=tuple(X[t-c:t]); a=N.setdefault(h,[0.]*K+[0.]); 
            # expected counts are kept too, so the learner corrects the model instead of replacing it
            b=[ (6*P[t][k]+a[k]) for k in range(K)]; g+=np.log2(b[X[t]]/sum(b)/P[t][X[t]]); a[X[t]]+=1
        o[f"learner {c}"]=g
    w=max(20,T//25); k=T//w; o["drift"]=((R[:k*w].reshape(k,w,K).sum(1))**2).sum()/T
    return o
def half(x,p):
    s=np.argsort(-p,1,kind="stable"); ps=np.take_along_axis(p,s,1); u=ps.cumsum(1)-ps/2; hi=(u>.5); r=(s==x[:,None]).argmax(1); b=hi[np.arange(len(x)),r].astype(int); q=(ps*hi).sum(1); return b,np.c_[1-q,q].clip(1e-4,1)
def measure(B,S,P):
    i=np.flatnonzero(B.read); o={}; x=S[i]; p=P[i]; a=x>0; w=p[a][:,1:]; w=w/w.sum(1,keepdims=True); y=x[a]-1
    for n,(s,q) in {"ALL":(x,p),"SIGNS":(y,w),"ALL halves":(half(x,p)),"SIGNS halves":(half(y,w))}.items():
        for k,v in stats(s,q).items(): o[n+": "+k]=v
    o["_bits line"]=-np.log2(p[np.arange(len(x)),x]).mean(); o["_bits sign"]=-np.log2(w[np.arange(len(y)),y]).mean(); o["_n"]=a.sum(); return o
def plant(B,th,rng,kind,f,ex=None):
    """message in one unbroken run of rows holding about a share f of the added signs"""
    txt=LAT; st=int(rng.integers(len(txt)-5000)); m=txt[st:st+4000]; al="abcdefghilmnopqrstuxyzkv"; 
    if kind=="A": t=rng.permutation(25); msg=[1+d for c in m for d in divmod(int(t[al.index(c)]),5)]
    elif kind=="A1": t=rng.integers(5,size=25); msg=[1+int(t[al.index(c)]) for c in m]
    else: t=rng.permutation(32); msg=[int(b) for c in m for b in format(int(t[al.index(c)]),"05b")]
    S,PR=B.simulate(th,rng,extra=ex); R=np.flatnonzero(B.read); need=int(f*len(R)); a=int(rng.integers(len(R)-need+1)); lo,hi=(0,B.n) if f==1 else (R[a],R[a+need-1]); ptr=0; cnt=np.zeros((len(B.P),7)); B.first_=B.first(S); C=th.reshape(-1,7); fa=np.array([0]+[FI[c] for c in A])
    pages=np.unique(B.page[lo:hi+1]); rows=np.flatnonzero(np.isin(B.page,pages)&B.read)
    for t_ in rows:
        i=np.array([t_]); Z=(np.hstack([B.X[i],B.dyn(S,i,cnt)])@C[:-1]+C[-1])[0]; Z=Z if ex is None else Z+ex[t_]; p=np.exp(Z-Z.max()); p/=p.sum(); x=int((p.cumsum()>rng.random()).argmax())
        if lo<=t_<=hi and x>0:
            if kind=="B":
                w=p[1:]/p[1:].sum(); s=np.argsort(-w,kind="stable"); u=(rng.random()+msg[ptr])/2; x=1+int(s[min((w[s].cumsum()<u).sum(),5)])
            else: x=msg[ptr]
            ptr+=1
        S[t_]=x; B.first_[t_]=fa[x] if x else B.r1[t_]; cnt[B.page[t_],x]+=1
    return S,ptr
GL=None
def genridge(B):
    """ridge for the generator, chosen so that simulated books are as predictable as the real one (level only, not order)"""
    real=-np.log2(B.crossp(B.S)[np.arange(B.n),B.S])[B.read].mean(); r=np.random.default_rng(9); o=[]
    for lam in (3,4,5,6,8):
        th=B.fitall(B.S,lam); v=[]
        for _ in range(4): S,_p=B.simulate(th,r); v.append(-np.log2(B.crossp(S)[np.arange(B.n),S])[B.read].mean())
        o.append((abs(np.mean(v)-real),lam)); print("  gen ridge",lam,"simulated bits per line %.3f, real %.3f"%(np.mean(v),real),flush=True)
    return min(o)[1]
if __name__=="__main__":
    import json; os.makedirs("choice/ord",exist_ok=True)
    LAT=re.sub("[^a-z]","",open("recut/texts/latin_clean.txt",encoding="utf8").read().lower().replace("j","i").replace("w","v")); LAT="".join(c for c in LAT if c in "abcdefghilmnopqrstuxyzkv")
    src,job,s0,n=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]); B=Book(build(src),20); fn=f"choice/ord/gen_{src}.json"
    if job=="gen": json.dump(genridge(B),open(fn,"w")); sys.exit()
    th=B.fitall(B.S,json.load(open(fn))); out=[]; t=time.time()
    for k in range(s0,s0+n):
        rng=np.random.default_rng([k,hash(job)%1000 if False else sum(map(ord,job))])
        if job=="real": S=B.S
        elif job in("null","fresh"): S,_=B.simulate(th,rng)
        elif job=="drift": e=rng.normal(0,.4,(len(B.P),7)); S,_=B.simulate(th,rng,extra=e[B.page])
        elif job=="tastes": e=rng.normal(0,.7,(len(B.P),7)); S,_=B.simulate(th,rng,extra=e[B.page])
        elif job[0]=="D": kind,f=job[1:].split("@"); S,ptr=plant(B,th,rng,kind,float(f),rng.normal(0,.7,(len(B.P),7))[B.page])
        else: kind,f=job.split("@"); S,ptr=plant(B,th,rng,kind,float(f))
        o=measure(B,S,B.crossp(S,seed=k if job!="real" else 0))
        if "@" in job: o["_msg"]=ptr
        out.append(o); json.dump(out,open(f"choice/ord/{src}_{job.replace('@','_')}_{s0}.json","w"),default=float)
        if k==s0: print(job,"%.1fs each"%(time.time()-t),flush=True)
