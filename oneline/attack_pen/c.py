"""Last checks on A plants: without the three steep sheets; leaf against leaf; best-of-groups with page order out."""
import sys; sys.path[:0]=["oneline/attack_pen"]
from core import *
ang=Y7["pen angle"][0]; edge=sheet(EDGE,1); m=H=="1A-plants"; HQ=np.array([a+b for a,b in zip(H,Q)]); k=m&(an<.1)
for n,p in (("anchored",an),("blind",pc)):
    print(n)
    for t,y in (("angle",ang),("EDGES",edge)): show(t+" without 3 steep sheets",p,y,1,mask=k); show("  page order out",p,y,1,mask=k,cov=(ORD,)); show("  inside quires",p,y,1,mask=k,lab=HQ,m=2)
    bl=[i for i in blocks(H,np.isfinite(ang),4)]; pr=[]
    for i in bl: pr.append(test(p,ang,1,mask=np.isin(np.arange(NS),i),cov=(ORD,),N=20000)[1])
    print("  page order out, p by group (4+ sheets)",np.round(pr,3),"best of",len(pr),"corrected %.3f"%(1-(1-min(pr))**len(pr)))
    L=[]
    for i in np.where(m)[0]: q=test(p,ang,1,mask=m&(np.arange(NS)!=i),cov=(ORD,),N=4000); L.append((round(float(q[0]),2),round(float(q[1]),3),KEY[i]))
    L.sort(); print("  page order out, leave one out",L[:3],L[-1])
print("leaves inside a sheet, A plants")
for t,f in (("angle",PEN),("EDGES",EDGE)):
    d=[]
    for i in np.where(m)[0]:
        s=SH[i]; P=[[q for q in s["pages"] if int(re.match(r"f(\d+)",q)[1])==x] for x in s["fol"]]; y=sheet(f,1,P); x=[anch(i,vec(cnt(p))) for p in P]
        if np.isfinite(y).all(): d.append((x[1]-x[0],gp(y[1],y[0])))
    a,b=np.array(d).T; o=a@b/np.sqrt(a@a*(b@b)); z=((g.integers(0,2,(20000,len(a)))*2-1)*a)@b/np.sqrt(a@a*(b@b)); print(f"  {t} r {o:+.2f} p {np.mean(abs(z)>=abs(o)):.3f} n {len(a)}; typical leaf step in place {np.std(a):.3f}, sheets spread {np.std(an[m]):.3f}")
