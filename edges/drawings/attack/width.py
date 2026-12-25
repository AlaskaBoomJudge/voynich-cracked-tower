"""Is the tie really in the narrowest gaps? The study's own per-pair values, sheets, shuffles, and what the leftover rests on."""
import sys; sys.path.insert(0,"..")
from voynich import *
boxes={}
for r in csv.DictReader(open(os.path.join(ROOT,"interruptions/measured.csv"),encoding="utf8")): boxes[(r["page"],r["locus"],int(r["pos"]),units(r["a"]),units(r["b"]))]=float(r["distance"])
R=read("ZL");Q=[p for p in pairs(R) if p[2]=="1"]
d=np.array([boxes.get((p[0],R[p[10]]["loc"],p[11]+1,p[8],p[9]),np.nan) for p in Q]);K=np.array([p[3] for p in Q]);S=code([p[1] for p in Q]);pg=code([p[0] for p in Q])
for nm,mt in(("place",False),("matched",True)):
    z=Score(Q,FN,match=mt);E=z.E["raw"]; i=np.flatnonzero((K=="g")&~np.isnan(d)&~np.isnan(E)); n=d[i]<.5
    ex=E[i][n].mean()-E[i][~n].mean(); r=np.random.default_rng(0); sh=[]
    for _ in range(4000):
        o=np.argsort(S[i]+r.random(len(i))*.9);o2=np.argsort(S[i],kind="stable");m=n.copy();m[o2]=n[o];sh.append(E[i][m].mean()-E[i][~m].mean())
    us=np.unique(S[i]);B=[]
    for _ in range(4000):
        c=np.bincount(r.choice(us,len(us)),minlength=S.max()+1)[S[i]]
        if c[n].sum(): B.append((c*n*E[i]).sum()/(c*n).sum()-(c*~n*E[i]).sum()/(c*~n).sum())
    print(nm,"narrow",n.sum(),"on",len(np.unique(S[i][n])),"sheets; narrow minus wide %.3f, sheet range %.2f to %.2f, shuffled within sheet as high %.3f"%(ex,*np.percentile(B,[2.5,97.5]),np.mean(np.array(sh)>=ex)))
    for cut in(.3,.4,.5,.6,.7,.8,1): m=d[i]<cut; print("   cut",cut,m.sum(),"%.3f vs %.3f"%(E[i][m].mean(),E[i][~m].mean()))
z=Score(Q,FN);E=z.E["raw"];g=np.flatnonzero((K=="g")&~np.isnan(E)); one=np.array([len(Q[j][8])==1 or len(Q[j][9])==1 for j in g]); print("mean at drawings",E[g].mean().round(3),"| pairs with a one-sign word",one.sum(),E[g][one].mean().round(3),"| rest",E[g][~one].mean().round(3))
c=defaultdict(list)
for j in g: c[(Q[j][8][-1],Q[j][9][0])].append(E[j])
for k,v in sorted(c.items(),key=lambda t:-sum(t[1]))[:8]: print("  ",k,len(v),round(sum(v),1),"of",round(E[g].sum(),1))
print("leave one sheet out, raw share:",end=" ")
o=[]
for s in np.unique(S[g]): zz=Score([p for p,t in zip(Q,S) if t!=s],FN); o.append((zz.calc("raw")[3],zz.calc("off")[3]))
o=np.array(o);print("raw %.2f to %.2f, off %.2f to %.2f"%(o[:,0].min(),o[:,0].max(),o[:,1].min(),o[:,1].max()))
# other split of the 6 training groups (fixed seed in the study)
import base2
out=[]
for sd in range(20):
    old=np.random.default_rng; np.random.default_rng=lambda q=0,old=old,sd=sd:old(sd+100); zz=Score(Q,FN); np.random.default_rng=old; out.append((zz.calc("off")[3],zz.calc("raw")[3]))
print("20 other training splits off/raw min max",np.min(out,0).round(2),np.max(out,0).round(2),"main median",np.median(np.max(out,1)).round(2))
