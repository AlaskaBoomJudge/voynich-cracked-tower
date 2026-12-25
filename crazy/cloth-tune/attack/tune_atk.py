import sys,re,random,time
import numpy as np
from collections import Counter,defaultdict
from base import *
sys.path.insert(0,os.path.join(R,"crazy/cloth-tune"));sys.path.insert(0,os.path.join(R,"crazy/cloth-tune/tune"))
LS=(7,9,12)
def pat(x,L):
    """for each start: distance back to the same sign inside the stretch, 0 if none"""
    n=len(x)-L+1;last=np.zeros(len(x),int);seen={}
    for i,c in enumerate(x): last[i]=i-seen.get(c,-10**6);seen[c]=i
    W=np.lib.stride_tricks.sliding_window_view(last,L);return np.where(W<=np.arange(L),W,0)
def page(s,runs):
    if runs: s=re.sub(r"(e|i)\1+",r"\1",s)
    x=np.frombuffer(s.encode("latin1","replace"),np.uint8);o=[]
    for L in LS:
        if len(x)<2*L: o+=[0,0];continue
        q=pat(x,L);W=np.lib.stride_tricks.sliding_window_view(x,L);bad=(W==63).any(1);rep=(q>0).sum(1);ok=np.flatnonzero((rep>=3)&~bad)
        if not len(ok): o+=[0,0];continue
        mx=q.max(1);mn=np.where(q>0,q,99).min(1);one=mx==mn        # all repeats at one distance = a doubled piece
        _,inv,ct=np.unique(q[ok]@np.random.default_rng(3).integers(1,2**50,L),return_inverse=True,return_counts=True)
        od=np.argsort(inv,kind="stable");st=np.r_[0,np.cumsum(ct)];a=b=0
        for g in np.flatnonzero(ct>1):
            i=ok[od[st[g]:st[g+1]]];A=W[i];d=(A[:,None]!=A[None]).all(2)&(np.abs(i[:,None]-i[None])>=L);c=int(np.triu(d,1).sum())
            if one[i[0]]: a+=c
            else: b+=c
        o+=[a,b]
    return o
def score(P): return np.array([sum((page("".join(w for l in p["L"] for w in l),r) for r in(0,1)),[]) for p in P],float)   # page x (2 runs x 3 L x [one-lag, mixed])
def test(P,B,seed,fzs=(None,)):
    ob=score(P);T=ob.sum(0).reshape(6,2);res={}
    for nm,near,k in fzs:
        fz=None if k is None else [frozen(p,k) for p in P]
        r=random.Random(seed);X=np.array([score(swap(P,r,near,fz)).sum(0).reshape(6,2) for _ in range(B)])
        X3=np.concatenate([X.sum(2)[:,:,None],X],2);O=np.c_[T.sum(1),T]
        Y=np.sqrt(X3);m=Y.mean(0);s=Y.std(0)+.05;z=(np.sqrt(O)-m)/s;mz=((Y-m)/s).max(1);p=(1+(mz>=z.max(0)).sum(0))/(B+1)
        res[nm]=(O,X3.mean(0),z,p)
    return res
def show(n,res):
    for nm,(O,E,z,p) in res.items():
        print(f"{n} | {nm}: p all {p[0]:.4f}, one-distance {p[1]:.4f}, mixed {p[2]:.4f}")
        for c,cn in enumerate(("all","one-dist","mixed")): print("     ",cn," ".join(f"{int(O[j,c])}/{E[j,c]:.0f}={O[j,c]/max(E[j,c],.5):.2f}({z[j,c]:+.1f})" for j in range(6)))
    sys.stdout.flush()
if __name__=="__main__":
    t=time.time();B=int(sys.argv[2])
    if sys.argv[1]=="v":
        for h in sys.argv[3]:
            for f in sys.argv[4].split(","): show(f"{f} scribe {h}",test(voy(f,h),B,11,(("page",0,None),("near",5,None),("near, 0-edit neighbours fixed",5,0),("near, 0-1 edit fixed",5,1),("near, 0-2 edits fixed",5,2)))); print(f"({time.time()-t:.0f}s)",flush=True)
    if sys.argv[1]=="practice":
        import tunes
        r=random.Random(8);c=lambda P:[dict(p,L=p["lines"],end=[0]*len(p["lines"])) for p in P];un=lambda P:[dict(p,lines=p["L"]) for p in P]
        H=(("near",5,None),)
        show("tunes real, moved",test(c(tunes.pages("real, moved",600,r)),B,1,H))
        for h in "13":
            V=voy("ZL",h)
            for q in(.02,.05,.1): show(f"scribe {h} habit fake, {q:.0%} tune",test(c(tunes.mixed(un(swap(V,r)),q,r)),B,1,H))
            for i in range(2): show(f"scribe {h} habit fake #{i}",test(swap(V,r),B,1,H))
        print(f"({time.time()-t:.0f}s)")
