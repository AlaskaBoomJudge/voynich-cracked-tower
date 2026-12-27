"""Closer look at A plants, the one group that carries the angle (picked after a.py)."""
import sys; sys.path[:0]=["oneline/attack_pen"]
from core import *
ang=Y7["pen angle"][0]; tt=Y7["thick-thin"][0]; bal=sheet(fa("bal",K),1); edge=sheet(EDGE,1); fake=sheet(lambda p:K[p]["fake"][0],1); HQ=np.array([a+b for a,b in zip(H,Q)]); m=H=="1A-plants"
print("A plants in place order: sheet, place, blind, angle, balanced, edges, made-up, thick-thin")
for i in sorted(np.where(m)[0],key=lambda i:an[i]): print(f"  {KEY[i]:9s} {an[i]:+.2f} {pc[i]:+.2f} {ang[i]:6.1f} {bal[i]:6.1f} {edge[i]:6.1f} {fake[i]:6.1f} {np.exp(tt[i]):.2f}")
fk=fake.copy(); photo=[sheet(f) for f in (lambda p:K[p]["ph"],lambda p:F[p]["lt"],lambda p:F[p]["sharp"],lambda p:K[p]["br"],lambda p:K[p]["rb"],lambda p:K[p]["tex"])]
for n,p in (("anchored",an),("blind",pc)):
    print("\n"+n)
    for t,y in (("angle",ang),("balanced",bal),("EDGES",edge)):
        show(t,p,y,1,mask=m); show(t+", ranks",p,y,1,mask=m,rank=True); show(t+", page order out",p,y,1,mask=m,cov=(ORD,)); show(t+", page order curve out",p,y,1,mask=m,cov=(ORD,(ORD-40)**2)); show(t+", inside quires",p,y,1,mask=m,lab=HQ,m=2); show(t+", made-up out",p,y,1,mask=m,cov=(fk,)); show(t+", page order + made-up out",p,y,1,mask=m,cov=(ORD,fk)); show(t+", 6 photo facts out",p,y,1,mask=m,cov=tuple(photo)); show(t+", quires A-G, page order out",p,y,1,mask=m&(ORD<60),cov=(ORD,))
    k=m&(an<.15); show("angle, without the two furthest sheets",p,ang,1,mask=k); show("  same, page order out",p,ang,1,mask=k,cov=(ORD,)); show("made-up angle",p,fake,1,mask=m); show("thick-thin, page order out",p,tt,mask=m,cov=(ORD,)); show("page order against angle, place out",ORD,ang,1,mask=m,cov=(p,)); show("  all groups",ORD,ang,1,cov=(p,)); show("place against page order",p,ORD,mask=m)
    # is A plants really different from the other groups? one common r against two
    x=test(p,ang,1,mask=m,N=10)[0]; y=test(p,ang,1,mask=~m,N=10)[0]; print(f"  A plants {x:+.2f}, the rest {y:+.2f}")
    bl=blocks(H,np.isfinite(ang),3); xx=[(p[i]-p[i].mean())/p[i].std() for i in bl]; yy=[dm(ang,bl,1)[i] for i in bl]; yy=[v/v.std() for v in yy]; f=lambda xs:max(abs(np.arctanh(np.clip(a@b/len(a),-.999,.999)))*np.sqrt(max(len(a)-3,.0)) for a,b in zip(xs,yy)); o=f(xx); z=[f([g.permutation(a) for a in xx]) for _ in range(20000)]; print(f"  best of the 5 groups, corrected: p {np.mean(np.array(z)>=o):.4f}")
