"""After seeing drifts.txt. (a) is the slow swing (19-24 sheets, all signs) only the known drift, bent because sheets are evenly spaced by rank? take out a cube of the place itself too. (b) closed ring with clumps and real sheet scatter: ends score and empty stretch"""
import io,contextlib
with contextlib.redirect_stdout(io.StringIO()): 
    import drifts; from drifts import *
pr=lambda *a:print(*a,flush=True); g=np.random.default_rng(16)
def show2(Y,pl,lab,deg):
    o=np.argsort(pl); Y=Y[o]; p=pl[o]; v=2*(p-p.min())/(p.max()-p.min())-1; B=[np.vander(x/23.5-1,4)]
    if deg: B.append(np.vander(v,deg+1)[:,:-1])
    if deg==-1: pass
    C=np.linalg.qr(np.hstack(B))[0]; q=[]
    for per in P:
        b=np.c_[np.cos(2*np.pi*x/per),np.sin(2*np.pi*x/per)]; b-=C@(C.T@b); q.append(np.linalg.qr(b)[0].T)
    q=np.array(q); f=lambda Y:(lambda r:(((q@r)**2).sum(1)/(r*r).sum(0)))(Y-C@(C.T@Y)); r=Y-C@(C.T@Y); e=f(Y); b=(e.max(),e.mean(1).max()); G=grp[o]; z=[]
    for _ in range(3000):
        w=np.arange(N)
        for a in set(G): i=np.where(G==a)[0]; w[i]=g.permutation(i)
        k=f(r[w]); z.append((k.max(),k.mean(1).max()))
    i,j=np.unravel_index(e.argmax(),e.shape); pr(f"  {lab}, place cube {'also out' if deg else 'kept'}: single {SG[j]} {P[i]:.1f}, all {P[e.mean(1).argmax()]:.1f}; p single, all {np.mean(np.array(z)>=np.array(b)-1e-12,0).round(3)}")
pr("== a. waves, leftovers shuffled inside groups")
for s in T:
    for h in (0,1):
        for d in (0,3): show2(shares(T[s],1-h),place(H[s][h]),f"{s} line from half {h+1}",d)
pr("== b. closed ring (360 deg), sheets in five clumps of the real sizes or even; sheet scatter = real spread off the main two directions, times k")
m=(H["ZL"][0]+H["ZL"][1])/2; c0=m-m.mean(0); sizes=[23,3,8,7,6]
D=np.linalg.svd(c0,full_matrices=False); L=c0-(c0@U.T)@U; L=L/np.sqrt(N-3)
def w2(kind,k,wide=25):
    if kind=="even": a=g.random(N)*2*np.pi
    else: ce=np.arange(5)*2*np.pi/5; a=np.concatenate([ce[i]+np.radians(wide)*g.standard_normal(n) for i,n in enumerate(sizes)])
    r=np.sqrt(c0.var(0)@ (np.ones(c0.shape[1]))*.45); c=mu+r*np.c_[np.cos(a),np.sin(a)]@U+k*g.standard_normal((N,N))@L; f=lambda:c+noise[g.integers(0,N,N)]*g.choice([-1,1],N)[:,None]; return f(),f()
for kind in ("even","clumps"):
    for k in (0,.7,1):
        z=[];e=[];rr=[]
        for _ in range(400): X,Y=w2(kind,k); z.append(score(X,Y,*far(X,Y))); q=gap(X,Y); e.append(q[0]); rr.append(q[1])
        pr(f"  {kind:7s} scatter x{k}: ends score middle {np.nanmedian(z):.2f}, share at or above .87 {np.mean(np.array(z)>=.87):.2f}; empty stretch middle {np.median(e):.0f}, share at or above the real 108 {np.mean(np.array(e)>=108):.2f}; radius unevenness {np.median(rr):.2f}, share at or above .24 {np.mean(np.array(rr)>=.24):.2f}")
