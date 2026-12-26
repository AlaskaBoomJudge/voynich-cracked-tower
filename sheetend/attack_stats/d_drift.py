"""false alarm rate of the pairing test, with smooth drift along the folios and no sheet effect; and power"""
from data import *; from b_perm import prep,leaves,matchings
import sys
P=load(Bg); r=np.random.default_rng(int(sys.argv[1]) if len(sys.argv)>1 else 0); NS=2000; T=1000
GR=[]
for g in Bg:
    Q=[p for p in P if p["g"]==g]; F=sorted({p["f"] for p in Q}); S=[next(p["s"] for p in Q if p["f"]==f) for f in F]; k=len(F); real=[(i,j) for i in range(k) for j in range(i+1,k) if S[i]==S[j]]
    M=np.array([real]+list(matchings(list(range(k))))); LH=np.array([real]+[list(zip([i for i,_ in real],h)) for h in itertools.permutations([j for _,j in real])]); m=sum(p["y"] for p in Q)/sum(p["n"] for p in Q)
    GR.append(dict(F=np.array(F),lf=np.array([F.index(p["f"]) for p in Q]),sh=np.array([sorted(set(S)).index(p["s"]) for p in Q]),n=np.array([p["n"] for p in Q]),M=M,LH=LH,mu=math.log(m/(1-m)),k=k))
def one(ell,vd,vs,vl,vp,shape=None):
    X=[]
    for g in GR:
        k=g["k"]; d=np.zeros(k)
        if vd:
            if shape=="hump": x=(g["F"]-g["F"].mean())/np.ptp(g["F"]); d=(1-6*x*x)*vd**.5*r.choice([-1,1])*1.2
            elif shape=="line": x=(g["F"]-g["F"].mean())/np.ptp(g["F"]); d=x*3.2*vd**.5*r.choice([-1,1])
            else: C=vd*np.exp(-np.abs(g["F"][:,None]-g["F"])/ell); d=np.linalg.cholesky(C+1e-9*np.eye(k))@r.normal(size=k)
        e=g["mu"]+(d+r.normal(0,vl**.5,k))[g["lf"]]+r.normal(0,vs**.5,9)[g["sh"]]+r.normal(0,vp**.5,len(g["n"])); y=r.binomial(g["n"],1/(1+np.exp(-e))); m=y.sum()/g["n"].sum(); X.append((g,np.bincount(g["lf"],y-m*g["n"])/(m*(1-m))**.5,np.bincount(g["lf"],g["n"]).astype(float)))
    o=[]
    for key in("M","LH"):
        a=b=0;C=E=0
        for g,R,n in X:
            I=g[key]; i=np.r_[0,r.integers(1,len(I),T)]; J=I[i]; a=a+(R[J[:,:,0]]*R[J[:,:,1]]).sum(1); b=b+(n[J[:,:,0]]*n[J[:,:,1]]).sum(1); C+=(R.sum()**2-(R*R).sum())/2;E+=(n.sum()**2-(n*n).sum())/2
        v=a/b-(C-a)/(E-b); o.append((1+(v[1:]>=v[0]-1e-12).sum())/(T+1))
    return o
if __name__=="__main__":
    V=.8**2
    for lab,a in [("no effect",(1,0,0,0,0)),("pages only",(1,0,0,0,V)),("leaf .5 page .5",(1,0,0,V/2,V/2)),("leaf only",(1,0,0,V,0))]+[(f"drift .7 length {l} leaves, page .3",(l,.7*V,0,0,.3*V)) for l in(1,2,4,8,20)]+[("hump .7, page .3",(1,.7*V,0,0,.3*V,"hump")),("straight .7, page .3",(1,.7*V,0,0,.3*V,"line"))]+[(f"POWER sheet {s}, rest page",(1,0,s*V,0,(1-s)*V)) for s in(.2,.35,.5,.8,1)]:
        q=np.array([one(*a) for _ in range(NS)]); print(f"{lab:42s} found at .05: any pairing {np.mean(q[:,0]<.05):.3f}, low with high {np.mean(q[:,1]<.05):.3f}; at .01: {np.mean(q[:,0]<.01):.3f} {np.mean(q[:,1]<.01):.3f}",flush=True)
