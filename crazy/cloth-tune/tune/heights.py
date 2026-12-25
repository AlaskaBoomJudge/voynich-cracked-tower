"""Test B: learn which signs are high or low on half the sheets, then ask whether contours come back at other heights on the other half."""
import sys,random,time;from tune import *;import tunes
L=9
def arr(P,code):
    x,pg=enc(P,1,code);W=np.lib.stride_tricks.sliding_window_view(x,L);ok=((W>0)&(W<63)).all(1);W=W[ok].astype(np.int64);p=pg[:len(ok)][ok]
    c=(W*Pw[:L]).sum(1)+p*Pw[40];_,n=np.unique(c,return_counts=True)
    return W,p,float((n*(n-1)/2).sum())
def ret(A,h):
    """pairs on a page with one contour, less pairs with the very same signs"""
    W,p,same=A;g=h[W];s=np.sign(np.diff(g,axis=1)).astype(np.int64)+1
    c=(s*3**np.arange(L-1)).sum(1)+p*3**L;n=np.bincount(c);return float((n*(n-1.)/2).sum()-same)
def run_b(P,B=99,seed=1,steps=1200,nr=20):
    r=random.Random(seed);code=codes(P);k=max(code.values() if code else [1]);sh=sorted({p["sheet"] for p in P});r.shuffle(sh);out=[]
    for a,b in((sh[::2],sh[1::2]),(sh[1::2],sh[::2])):
        tr=[p for p in P if p["sheet"] in a];te=[p for p in P if p["sheet"] in b]
        A=arr(tr,code);N=[arr(load.swapped(tr,r),code) for _ in range(3)]
        f=lambda h:np.log(ret(A,h)/np.mean([ret(n,h) for n in N]))
        best=(-9,None)
        for start in range(3):
            h=np.array([0]+r.sample(range(1,63),62)+[0])
            h[1:63]=np.argsort(np.argsort(h[1:63]))+1;v=f(h)
            top=min(k,22)
            for _ in range(steps//3):
                i,j=r.sample(range(1,top+1),2);q=h.copy();q[i],q[j]=h[j],h[i];w=f(q)
                if w>v: h,v=q,w
            if v>best[0]: best=(v,h)
        h=best[1];T=arr(te,code);X=[arr(load.swapped(te,r),code) for _ in range(B)]
        def z(h): n=np.array([ret(x,h) for x in X]);t=ret(T,h);return (t-n.mean())/n.std(),t/n.mean()
        zz=z(h);rnd=[]
        for _ in range(nr): q=h.copy();y=list(q[1:min(k,22)+1]);r.shuffle(y);q[1:min(k,22)+1]=y;rnd.append(z(q)[0])
        out.append((best[0],zz[0],zz[1],np.mean(rnd),np.max(rnd)))
    return out
def say(n,P,**k):
    t=time.time();o=run_b(P,**k);print(f"{n:42s} "+" | ".join(f"other half z {a[1]:5.2f} ({a[2]:.3f} x), random heights mean {a[3]:5.2f} top {a[4]:5.2f}" for a in o)+f"  ({time.time()-t:.0f}s)",flush=True)
if __name__=="__main__":
    S=lambda h,i:load.text(f"recut/texts/seam_ZL_{h}_{i}.txt");r=random.Random(5);K=dict(B=30,steps=450)
    if sys.argv[1]=="practice":
        say("tunes real, moved",tunes.pages("real, moved",1200,r),**K);say("tunes made, moved",tunes.pages("made, moved",1200,r),**K)
        for q in(.4,.1): say(f"scribe 1 fake with {q:.0%} tune",tunes.mixed(S("1",1),q,r),**K)
        say("join-only fake 1",S("1",1),**K);say("join-only fake 23",S("23",1),**K);say("habit fake 1",load.swapped(load.voy("ZL","1"),r),**K)
        for f in("latin_clean","german_clean","selfcopy_1"): say(f,load.text(f"recut/texts/{f}.txt",maxl=1500),**K)
    else:
        for f in("ZL","IT"):
            for h in("1","2","3","23"): say(f"Voynich {f} scribe {h}",load.voy(f,h),**K)
