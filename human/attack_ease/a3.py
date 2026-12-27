"""Attack 3. Two-step residuals against one joint fit; planted tightening; whole sheets redrawn."""
from core import *
from pen import D,fr,fit
D=[d for d in D]; pg=[d[0] for d in D]; W=[d[1] for d in D]; wd=np.array([d[2] for d in D],float); print(len(D),"words; mean width px %.1f"%wd.mean(),"widths off the 3 px grid:",int(sum(x%3!=0 for x in wd)))
F0=np.array([fr(p,w) for p,w in zip(pg,W)])
HC=defaultdict(Counter); SC=defaultdict(Counter)
for p,L in PG.items():
    for _,l in L:
        for w in l:
            if w: HC[style(p)][w]+=1; SC[style(p),key(p)][w]+=1
F1=np.array([HC[style(p)][w]-SC[style(p),key(p)][w] if p in PG else -1 for p,w in zip(pg,W)])
def feats(joins,tri=False):
    c=lambda w:list(w)+(["|".join(z) for z in zip(("#",)+w,w+("#",))] if joins else [])+(["~".join(z) for z in zip(("#",)+w,w,w[1:]+("#",))] if tri else [])
    n=Counter(z for w in W for z in c(w)); F=[z for z,k in n.items() if k>=(20 if "|" not in z else 40) and ("~" not in z or k>=40)]; ix={z:i for i,z in enumerate(F)}; X=np.zeros((len(W),len(F)+1))
    for r,w in enumerate(W):
        for z in c(w): X[r,ix.get(z,len(F))]+=1 if z in ix or len(z)<4 and "|" not in z else 0
    return X
ids=sorted(set(pg)); pi=np.array([ids.index(p) for p in pg]); n=np.bincount(pi); cen=lambda v:v-(np.bincount(pi,v)/n)[pi]
def yy(w): return w/(np.bincount(pi,w)/n)[pi]
def dum(f): return np.column_stack([(f>2)&(f<10),(f>9)&(f<50),f>=50]).astype(float)
S=[sheet(p) for p in pg]; SK=sorted(set(S),key=str); si=np.array([SK.index(s) for s in S]); I=[np.where(si==k)[0] for k in range(len(SK))]
def joint(X,f,w,B=400,extra=None,rows=None,lam=.01):
    Z=np.column_stack([dum(f)]+([extra] if extra is not None else [])+[X]); Z=np.column_stack([cen(Z[:,j]) for j in range(Z.shape[1])]); y=cen(yy(w)); r=np.ones(len(y),bool) if rows is None else rows
    R_=np.eye(Z.shape[1])*lam; R_[:3,:3]=np.eye(3)*1e-6
    A=[Z[i[r[i]]].T@Z[i[r[i]]] for i in I]; b=[Z[i[r[i]]].T@y[i[r[i]]] for i in I]; s=lambda c:100*np.linalg.solve(sum(k*a for k,a in zip(c,A) if k)+R_,sum(k*a for k,a in zip(c,b) if k))[:3]
    e=s(np.ones(len(I))); 
    if not B: return e
    g=np.random.default_rng(1); return e,ci(np.array([s(np.bincount(g.integers(0,len(I),len(I)),minlength=len(I))) for _ in range(B)]))
def two(X,f,w):
    e,_,_=fit(X,yy(w),pg); return 100*(e[f>=50].mean()-e[f<3].mean())
def boot2(X,f,w):
    e,_,_=fit(X,yy(w),pg); g=np.random.default_rng(1); v=[]
    for _ in range(500): q=np.concatenate([I[k] for k in g.integers(0,len(I),len(I))]); v.append(100*(e[q][f[q]>=50].mean()-e[q][f[q]<3].mean()))
    return ci(v)
XS=feats(0); XJ=feats(1); XT=feats(1,True); sh=lambda t,r:print(f"{t:58s} common minus rare %+.2f [%+.2f, %+.2f]   (mid bins %+.2f %+.2f)"%(r[0][2],r[1][0][2],r[1][1][2],r[0][0],r[0][1]),flush=True)
for t,X in (("signs",XS),("signs+joins",XJ)): print(f"their two-step, {t}: {two(X,F0,wd):+.2f} [%+.2f, %+.2f]"%tuple(boot2(X,F0,wd))); sh("one joint fit, "+t,joint(X,F0,wd))
for q in (3.,.3,.001): sh(f"  signs+joins, ridge {q}",joint(XJ,F0,wd,lam=q))
sh("joint, signs+joins+triples",joint(XT,F0,wd))
sh("joint, signs+joins, frequency inside own hand label",joint(XJ,F1,wd,rows=F1>=0))
ln=np.array([len(w) for w in W]); L1=np.column_stack([ln==k for k in range(1,10)]).astype(float); sh("joint, signs+joins, word length as steps",joint(XJ,F0,wd,extra=L1))
for h in "123": sh(f"joint, signs+joins, hand label {h}",joint(XJ,F0,wd,rows=np.array([INFO[p]==h for p in pg])))
for a,b in((2,3),(4,4),(5,5),(6,9)): sh(f"joint, signs+joins, words of {a} to {b} signs",joint(XJ,F0,wd,rows=(ln>=a)&(ln<=b)))
pos=[]

print("\nplanted: words seen 50+ times narrowed on top of what is there, before rounding to the 3 px grid; CHANGE in each measure (mean of 10)")
g=np.random.default_rng(3)
for s in(.01,.02,.04):
    o=[]
    for _ in range(10):
        u0=wd+g.uniform(-1.5,1.5,len(wd)); a=np.maximum(3,3*np.round(u0*(1-s*(F0>=50))/3)); b=np.maximum(3,3*np.round(u0/3)); o.append([two(XS,F0,a)-two(XS,F0,b),two(XJ,F0,a)-two(XJ,F0,b),joint(XS,F0,a,0)[2]-joint(XS,F0,b,0)[2],joint(XJ,F0,a,0)[2]-joint(XJ,F0,b,0)[2]])
    print(f"  {100*s:.0f} percent tighter: two-step signs %+.2f, two-step signs+joins %+.2f, joint signs %+.2f, joint signs+joins %+.2f"%tuple(np.mean(o,0)),flush=True)
# null: made widths from the sign+join fit with no frequency effect, real residuals reshuffled in page
e,Xc,yc=fit(XJ,yy(wd),pg); base=yy(wd)-e; e=e-(np.bincount(pi,e)/n)[pi]; m=(np.bincount(pi,wd)/n)[pi]; o=[]
for _ in range(40):
    q=np.arange(len(e))
    for k in range(len(ids)): a=np.where(pi==k)[0]; q[a]=a[g.permutation(len(a))]
    w=np.maximum(3,3*np.round((base+e[q])*m/3)); o.append([two(XJ,F0,w),joint(XJ,F0,w,0)[2],joint(XJ,F0,w,0,lam=3.)[2]]+[joint(XJ,F0,w,0,rows=k)[2] for k in (ln==4,ln==5,np.array([INFO[p]=='1' for p in pg]))])
print("made with NO effect, 40 runs: two-step %+.2f sd %.2f, joint %+.2f sd %.2f"%(np.mean(o,0)[0],np.std(o,0)[0],np.mean(o,0)[1],np.std(o,0)[1]))

print("same made data, joint fits: ridge 3 / words of 4 / words of 5 / hand label 1, mean",np.round(np.mean(o,0)[2:],2),"sd",np.round(np.std(o,0)[2:],2))
