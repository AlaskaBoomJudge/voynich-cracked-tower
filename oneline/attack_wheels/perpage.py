"""Same inside test and mark (slope degree 2), but the planted wheel starts at a random point on EVERY page: covers any page order inside the sheet and restarts. Also the other series."""
from inside import *; import wheels
def pj2(a):
    c,P,q,kd,k,seed,m,d,mk=a; t=Txt("ZL"); f=fr(t,c); g=np.random.default_rng([15,c,P,int(q*100),len(kd),k,seed]); Y=t.Y.copy(); y=Y[:,k].copy(); ok=np.isfinite(y); hit=(g.random(len(y))<q)&ok
    x=np.arange(len(y)) if c==0 else t.L; o=g.random(t.pg.max()+1); ph=(x/P+o[t.pg])%1; rk=abs(2*ph-1) if kd=="smooth" else (g.permutation(8)[(ph*8).astype(int)]+.5)/8
    for i in range(N): s=np.where((t.S==i)&ok)[0]; v=np.sort(y[s]); j=s[hit[s]]; y[j]=v[(rk[j]*len(v)).astype(int).clip(0,len(v)-1)]
    Y[:,k]=y; z=(Wpow(t,slope(t,t.lines(Y,"page")[0],2),c,f)-m)/d; b=best(z,f); return a[:4],k,b[0]>=mk and b[2]==k
if __name__=="__main__":
    M={}
    with ProcessPoolExecutor(6) as ex:
        for c in (0,1):
            t=Txt("ZL"); z=np.concatenate(list(ex.map(null,[("ZL",c,2,i,50) for i in range(6)]))); m,d=z.mean(0),z.std(0); M[c]=(m,d,np.quantile(((z-m)/d).reshape(len(z),-1).max(1),.95))
        D=defaultdict(list)
        for a,k,h in ex.map(pj2,[(c,P,q,kd,k,i,*M[c]) for c,Ps in ((0,(100,200)),(1,(12,24))) for P in Ps for kd in ("smooth","jumbled") for q in (.1,.25) for k in range(11) for i in range(12)],chunksize=5): D[a].append((k,h))
        print("found, all 11 series; five common ones (k ch/sh -y -l qo-); by series",SER)
        for a,r in D.items(): r=np.array(r,float); b=[r[r[:,0]==k,1].mean() for k in range(11)]; print(["words","lines"][a[0]],a[1],f"{a[2]:.0%}",a[3],round(np.mean(b),2),round(np.mean([b[k] for k in SMP]),2),np.round(b,1).tolist(),flush=True)
