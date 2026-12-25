from c5 import *
import time
def fit(X,k,rng,sh,re_):
    best=None; ns=np.bincount(sh)[:,None]
    for _ in range(re_):
        b=np.zeros((sh.max()+1,X.shape[1])); m=np.array([X[sh==s].mean(0) for s in range(sh.max()+1)]); v=np.maximum(m.var(0)-1,.1)
        for frac in (0,.5,1,1,1,1):
            t=kmeans(X-b[sh],k,rng,2,25); C=np.array([(X-b[sh])[t==j].mean(0) if (t==j).any() else np.zeros(X.shape[1]) for j in range(k)]); r=X-C[t]; s2=r.var(0)+.3
            b=np.zeros_like(b); np.add.at(b,sh,r); b=frac*b/ns*(v/(v+s2/ns))
        e=((X-b[sh]-C[t])**2).sum()+((b**2)/v).sum()
        if best is None or e<best[0]: best=(e,t,b)
    return best[1:]
def types2(B,rng,ks=(2,3,4,5,6,8,10,13,16,20,25,30),npc=12):
    X=B.half(None); U=np.linalg.svd(X,full_matrices=False)[2][:npc]; X=X@U.T; A=[B.half(0)@U.T,B.half(1)@U.T]; sh=np.zeros(len(X),int)
    for a,x in enumerate(B.sheets): sh[[i for l in x for i in l]]=a
    err=[]
    for k in ks:
        e=0
        for a,b in((0,1),(1,0)):
            t,o=fit(A[a],k,rng,sh,1); Y=A[b]-o[sh]; S=np.zeros((k,Y.shape[1])); np.add.at(S,t,Y); c=np.bincount(t,minlength=k); m=np.where((c[t]>1)[:,None],(S[t]-Y)/np.maximum(c[t]-1,1)[:,None],0); e+=((Y-m)**2).sum()
        err.append(e)
    k=ks[int(np.argmin(err))]; return fit(X,k,rng,sh,4)[0],k
def best_reader(B,rng,s,mult,comp):
    """true styles and offsets known, only word noise"""
    S,W=comp; u,t=np.unique(s,return_inverse=True); C=draw(W,len(u),rng); C-=C[t].mean(0); C*=mult*np.sqrt(np.trace(W)/np.trace(C[t].T@C[t]/len(t))); w=B.white; Y=(C[t]+draw(B.Sw,len(t),rng)/np.sqrt(B.n)[:,None])@w; Cw=C@w
    f=np.log(np.bincount(t)/len(t)); return (-.5*((Y[:,None]-Cw[None])**2).sum(2)*B.n[:,None]+f).argmax(1),len(u),t
if __name__=="__main__":
    B=voyb("ZL"); rng=np.random.default_rng(2); O=shuffles(B,1000,rng); cp=comps(B); ix=[p["idx"] for p in B.P]; out=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"practice2.txt"),"w",encoding="utf8")
    def line(n,r,x=""):
        p=np.array([a[0] for a in r]); s=f"{n:42s} trials {len(r)} | G p<=.02 {np.mean(p<=.02):.2f} p<=.002 {np.mean(p<=.002):.2f} median {np.median(p):.3f} | types {np.median([a[1] for a in r]):.0f} {x}"; print(s,flush=True); out.write(s+"\n"); out.flush()
    for m in (1,2,4):
        r=[];ac=[]
        for _ in range(40):
            s=latin(rng,ix[-1]+1)[ix]; t,k,q=best_reader(B,rng,s,m,cp); ac.append((t==q).mean()); r.append((test(B,t,k,O)[0][0],k))
        line(f"best possible reader, spread x{m}",r,f"| pages read right {np.mean(ac):.0%}")
    for m in (1,2,4):
        r=[]
        for _ in range(12):
            s=latin(rng,ix[-1]+1)[ix]; C=synth(B,rng,letters=s,mult=m,comp=cp); t,k=types2(C,rng); r.append((test(C,t,k,O)[0][0],k))
        line(f"PLANT, amended sorter, spread x{m}",r)
    r=[]
    for _ in range(16): C=synth(B,rng,face=.5,comp=cp); t,k=types2(C,rng); r.append((test(C,t,k,O)[0][0],k))
    line("FAKE sheet pattern, facing likeness .5",r)
