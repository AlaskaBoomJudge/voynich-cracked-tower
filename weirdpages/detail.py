from core import *
from math import lgamma,log,exp
P,dull=load("ZL"); I,_=load("IT"); I=dict(I); B=Book(P); ix={n:i for i,n in enumerate(B.names)}; nw=B.nw
un=lambda w:w.replace("T","cth").replace("K","ckh").replace("P","cph").replace("F","cfh").replace("C","ch").replace("S","sh")
def ptail(k,mu): # P(X>=k) or <=, Poisson
    f=lambda j:exp(-mu+j*log(mu)-lgamma(j+1)) if mu>0 else float(j==0)
    lo=sum(f(j) for j in range(0,int(k)+1)); return 1-lo+f(int(k)),lo
def show(n,g=None):
    i=ix[n]; me=B.pg==i; g=g or B.G[i]; mem=GMEM(g,B.G); mem[i]=False; pe=mem[B.pg]; d=dull[n]
    print("\n=====",n,meta[n],"compared with",g,mem.sum(),"pages; lines",me.sum(),"words",nw[me].sum(),dict(d))
    for k in HIST:
        X=B.X[k]; a=X[me].sum(0); b=X[pe].sum(0); r=[]
        for j,l in enumerate(B.lab[k]):
            mu=b[j]/b.sum()*a.sum(); up,lo=ptail(a[j],max(mu,.05)); r.append((min(up,lo),l,int(a[j]),round(float(mu),1)))
        r.sort(); print(" ",k,"; ".join(f"{un(l)} {x} v {m}" for p,l,x,m in r[:9] if p<.02))
    g=[(w) for l in np.where(me)[0] for w in B.good[l]]; C=Counter(g); print("  adj %d of %d (peers %.3f)"%(*B.adj[me].sum(0),B.adj[pe].sum(0)[0]/B.adj[pe].sum(0)[1]),"distinct",len(C)); u=[un(w) for w in C if len(B.pw[w])==1]; print("  only here",len(u),"kinds, tokens share %.2f v peers %.2f"%(B.uq[me].sum()/nw[me].sum(),B.uq[pe].sum()/nw[pe].sum()),u[:50])
    print("  commonest",[(un(w),c,B.C[w]) for w,c in C.most_common(12)])
    if n in I: z=[w for l in I[n] for w in l[0]]; print("  words also in IT %.2f"%(sum((Counter(g)&Counter(z)).values())/len(g)))
if __name__=="__main__":
    for a in sys.argv[1:]: show(*a.split(":")); 
    for a in sys.argv[1:]:
        n=a.split(":")[0]; print("\n#",n); [print("  "," ".join(un(w) for w in l[0]),"|P" if l[1] else "","|E" if l[2] else "") for l in P[ix[n]][1][:14 if len(P[ix[n]][1])>25 else 99]]
