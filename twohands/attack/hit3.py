"""Third round: same-spacing pages again after size, darkness, sharpness, stroke, tilt are taken out; labels 2-5 over many splits; box check control one line off."""
import sys; sys.path[:0]=["twohands","twohands/attack"]
import run as T; from hit import *; from itertools import combinations as cb
pr=lambda *a:print(*a,flush=True); S=PS[CP]; spT=np.array([T.crowd(p) for p in pages]); _,N=T.read("half"); Z=np.array([N[p][:5] for p in pages]); Z=np.nan_to_num((Z-np.nanmean(Z,0))/np.nanstd(Z,0))
def resid(R,how):
    """page facts out of every measure; slopes between pages of one sheet, or between sheets and pages inside one style"""
    P=np.array([[np.nanmean(R[CP==i,j]) if np.isfinite(R[CP==i,j]).any() else 0 for j in range(R.shape[1])] for i in range(len(pages))]); G=PS if how=="sheet" else Y[PS].astype(int); c=lambda q:q-np.array([q[G==G[i]].mean(0) for i in range(len(pages))]); w=np.sqrt(np.bincount(CP,minlength=len(pages)))[:,None]; A,B=c(Z)*w,c(P)*w; b=np.linalg.solve(A.T@A+.02*np.trace(A.T@A)/5*np.eye(5),A.T@B); return R-(Z@b)[CP]
for src in("OWN","LET"):
    nm,R0=clean(src)
    for h in("none","sheet","style"):
        R=R0 if h=="none" else resid(R0,h); X=score(R,Y,n=20); PM=np.array([wordscore(R,n=10)[CP==i].mean() for i in range(1)]) if 0 else None; ws=wordscore(R,n=10); PM=np.array([ws[CP==i].mean() for i in range(len(pages))]); m1=lambda I:np.mean([PM[PS==i].mean() for i in I]); full=m1(IB)-m1(IA); Q=np.array([spT[PS==i].mean() for i in range(NS)]); o=[]
        for w_ in((30,36),(32,36),(33,37)):
            m=(spT>=w_[0])&(spT<=w_[1]); a=sorted(set(PS[m&~Y[PS]])); b=sorted(set(PS[m&Y[PS]])); v=np.array([PM[m&(PS==i)].mean() for i in a+b]); y=np.r_[np.zeros(len(a),bool),np.ones(len(b),bool)]; g=np.random.default_rng(2); f=v[y].mean()-v[~y].mean(); z=[(lambda q:v[q].mean()-v[~q].mean())(g.permutation(y)) for _ in range(3000)]; bo=[(g.choice(v[y],y.sum()).mean()-g.choice(v[~y],(~y).sum()).mean())/full for _ in range(3000)]; o.append(f"{w_[0]}-{w_[1]} px ({len(a)}A {len(b)}B sheets) {100*f/full:.0f}% ({100*np.quantile(bo,.025):.0f} to {100*np.quantile(bo,.975):.0f}) p {(1+sum(t>=f for t in z))/3001:.3f}")
        r=spearmanr(Q[~Y],X[~Y]); pr(f"{src}, page facts out: {h}: ranking {auc(X,Y):.2f}; spacing-score inside A rho {r[0]:+.2f} p {r[1]:.3f}; one fit with spacing {anc(X,Q[:,None],0)} of {X[Y].mean()-X[~Y].mean():+.2f}; share of the letter step on same-spacing pages:",*o)
pr("B pages at 33-37 px (their measure):",[(p,K[OF[p]],round(float(s),1)) for p,s in zip(pages,spT) if 33<=s<=37 and Y[OF[p]]])
H=np.array([s["H"] for s in SH]); i2,i5=np.nonzero(H=="2")[0],np.nonzero(H=="5")[0]; al=np.r_[i2,i5]; Rr,_=T.read("half"); c=Counter(r["word"] for r in {(r["page"],r["box"]):r for r in Rr}.values()); w=[x for x,_ in c.most_common()]
for t in("OWN","LET","original"):
    g=np.random.default_rng(7); D25=0; q=np.zeros(21); ab=0; R=clean(t)[1] if t!="original" else 0; ra=[]
    for _ in range(20):
        if t=="original": v=list(g.permutation(w)); _,p,s=T.halves(Rr,N,v[::2],v[1::2]); p,s=T.unit(p,s)
        else: _,p,s,_=pair(R,g)
        d2=lambda i,j:(p[i].mean(0)-p[j].mean(0))@(s[i].mean(0)-s[j].mean(0)); k=np.array([d2(np.setdiff1d(al,c_),np.array(c_)) for c_ in cb(al,2)]); q+=k/20; D25+=d2(i2,i5)/20; ab+=d2(IA,IB)/20; a5=[(lambda e:d2(np.setdiff1d(IA,e),e))(g.choice(IA,2,False)) for _ in range(100)]; ra+=a5
    pr(f"labels 2 against 5, {t}, 20 word splits averaged: {D25:.1f}; A-B {ab:.1f}; rank {(q>=D25-1e-9).sum()} of 21; two random A sheets against the other A: median {np.median(ra):.1f}, 95% {np.quantile(ra,.95):.1f}")
# box control
import ext; from ext import *
def ctl(a): p,dy=a; return [(r[0],r[2],r[-1]) for r in ext.crops(p,dy)]
if __name__=="__main__":
    pg=[p for p in ext.PG][::3]; g0=np.random.default_rng(1)
    B0=[r for o in map(ctl,[(p,0) for p in ext.PG]) for r in o]; B1=[r for o in map(ctl,[(p,-float(spT[pages.index(p)])) for p in pg]) for r in o]
    f=lambda q:(lambda v:v/(np.linalg.norm(v)+1e-6))((lambda s:s-s.mean())(nd.gaussian_filter(q,3)[::3,::3])); n=Counter(r[1] for r in B0); big=[w for w in n if n[w]>=40]; TT={w:np.mean([f(r[2]) for r in B0 if r[1]==w and r[0] not in pg],0) for w in big}
    for nme,Q in(("boxes as fitted",[r for r in B0 if r[0] in pg]),("same boxes moved one line up",B1)): z=[(lambda x:np.mean([(x*TT[r[1]]).sum()>(x*TT[w]).sum() for w in big if w!=r[1]]))(f(r[2])) for r in Q if r[1] in big]; pr(f"box check control, {nme}: right word beats others {np.mean(z):.2f}, n {len(z)}")
