"""Fairer planted messages and a better-tuned page-favourite comparison, using the first study's own measures.
python ord2.py SRC JOB SEED N ; writes choice/attack/ord/SRC_JOB_SEED.json (never into choice/ord)"""
import sys,json,os,time; sys.path[:0]=["choice"]
from order import *
src,job,s0,n=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]); os.makedirs("choice/attack/ord",exist_ok=True)
AL="abcdefghilmnopqrstuxyzkv"; T_=re.sub("[^a-z]","",open("recut/texts/latin_clean.txt",encoding="utf8").read().lower().replace("j","i").replace("w","v")); T_="".join(c for c in T_ if c in AL)
B=Book(build(src),20); th=B.fitall(B.S,json.load(open(f"choice/ord/gen_{src}.json"))); fa=np.array([0]+[FI[c] for c in A]); R=np.flatnonzero(B.read)
MIX=np.bincount(B.S[R],minlength=7)[1:]/(B.S[R]>0).sum(); LF=np.array([T_.count(c) for c in AL])/len(T_)
def table(rng,k,tries=3000):
    """letters -> k signs each; signs then have about the real overall mix"""
    best=None
    for _ in range(tries):
        if k==1: t=rng.choice(6,size=(24,1),p=MIX)
        else:
            c=rng.choice(36,size=24,replace=False,p=(np.outer(MIX,MIX).ravel()+.002)/((np.outer(MIX,MIX)+.002).sum())); t=np.c_[c//6,c%6]
        m=sum(np.bincount(t[:,j],LF,6) for j in range(k))/k; d=np.abs(m-MIX).sum()
        if best is None or d<best[0]: best=(d,t)
        if d<.06: break
    return best[1]
def plant2(kind,f,rng,ex=None,c=1.):
    st=int(rng.integers(len(T_)-6000)); m=[AL.index(x) for x in T_[st:st+5000]]; C=(th*c).reshape(-1,7); k=2 if kind.startswith("M2") else 1
    tb=table(rng,k); msg=[1+int(s) for x in m for s in tb[x]]
    if kind in("CLASS","WHETHER"): t=rng.permutation(32); msg=[int(b) for x in m for b in format(int(t[x]),"05b")]
    need=int(f*len(R)); a=int(rng.integers(len(R)-need+1)); on=np.zeros(B.n,bool)
    if kind.endswith("scatter"): on[R]=rng.random(len(R))<f
    else: on[R[a:a+need]]=True
    S=np.zeros(B.n,int); cnt=np.zeros((len(B.P),7)); B.first_=B.first(S); ptr=0; key={}
    lo=np.array([1,0,1,0,1,0])   # fixed classes y s o / d t p for CLASS
    for t_ in R:
        i=np.array([t_]); Z=(np.hstack([B.X[i],B.dyn(S,i,cnt)])@C[:-1]+C[-1])[0]
        if ex is not None: Z=Z+ex[t_]
        p=np.exp(Z-Z.max()); p/=p.sum(); x=int((p.cumsum()>rng.random()).argmax())
        if on[t_]:
            if kind=="WHETHER":   # added or not = the bit; the sign itself by habit
                x=0 if msg[ptr]==0 else 1+int(rng.choice(6,p=p[1:]/p[1:].sum())); ptr+=1
            elif x>0:
                if kind=="CLASS": w=p[1:]*(lo==msg[ptr])+1e-12; x=1+int(rng.choice(6,p=w/w.sum()))
                elif "page" in kind: key.setdefault(B.page[t_],None); key[B.page[t_]]=table(rng,1,60) if key[B.page[t_]] is None else key[B.page[t_]]; x=1+int(key[B.page[t_]][m[ptr]][0])
                else: x=msg[ptr]
                ptr+=1
        S[t_]=x; B.first_[t_]=fa[x] if x else B.r1[t_]; cnt[B.page[t_],x]+=1
    return S,ptr
if job=="tune":
    real=-np.log2(B.crossp(B.S)[np.arange(B.n),B.S])[B.read].mean(); 
    def quick(S):
        P=B.crossp(S); x=S[R]; p=P[R]; q=(np.eye(7)[x]-p)/np.sqrt((p*(1-p)).mean(0)+1e-3); T=len(x); return -np.log2(p[np.arange(T),x]).mean(),sum(((q[:-k]*q[k:]).sum()/np.sqrt(T-k))**2 for k in range(2,21))
    print("real",quick(B.S),flush=True)
    for c in (1.,1.2,1.4,1.6):
        for sg in (0,.4,.6,.8):
            v=[]
            for k in range(8): rng=np.random.default_rng([k,7]); e=rng.normal(0,1,(len(B.P),7))*sg; S,_=B.simulate(th*c,rng,extra=e[B.page]); v.append(quick(S))
            v=np.array(v); print(f"scale {c} favourites {sg}: bits {v[:,0].mean():.3f} echo total {v[:,1].mean():.0f} ({v[:,1].std():.0f})",flush=True)
    sys.exit()
out=[];t0=time.time()
for k in range(s0,s0+n):
    rng=np.random.default_rng([k,sum(map(ord,job)),11]); q=job.split("@"); ptr=0
    if q[0]=="tuned": c,sg=float(q[1]),float(q[2]); S,_=B.simulate(th*c,rng,extra=(rng.normal(0,sg,(len(B.P),7)))[B.page])
    elif q[0][0]=="T": c,sg=float(q[2]),float(q[3]); S,ptr=plant2(q[0][1:],float(q[1]),rng,(rng.normal(0,sg,(len(B.P),7)))[B.page],c)
    else: S,ptr=plant2(q[0],float(q[1]),rng)
    o=measure(B,S,B.crossp(S,seed=k)); o["_msg"]=ptr; out.append(o); json.dump(out,open(f"choice/attack/ord/{src}_{job.replace('@','_')}_{s0}.json","w"),default=float)
    if k==s0: print(job,"%.1fs each"%(time.time()-t0),flush=True)
