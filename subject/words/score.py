from words import *
def report(row,lo=None,hi=None,quiet=False):
    F,y,bk=loadp(row); f=np.array([fam(b) for b in bk]); P=np.zeros((len(y),4))
    for g in set(f): t=f!=g; P[~t]=Clf(F[t],y[t]).p(F[~t])
    k=np.ones(len(y),bool) if lo is None else (F[:,8]>=lo)&(F[:,8]<=hi); fk=np.array([b.startswith(FAKE) for b in bk]); h=P.argmax(1)
    if not quiet:
        print("\n==",row,"" if lo is None else f"total movement {lo:.3f} to {hi:.3f}")
        for nm,m in(("all",k),("real books",k&~fk),("Voynich-like",k&fk),("star list with plants",k&(f=="ownstars"))):
            print(f" {nm}: right {np.mean(h[m]==y[m]):.2f} (n {m.sum()}, guess .25)"); print("   truth->said     "+" ".join(f"{c:>8s}" for c in CL))
            for c in range(4): q=m&(y==c); print(f"   {CL[c]:14s} "+" ".join(f"{np.mean(h[q]==j):8.2f}" for j in range(4)),f" n {q.sum()}")
        S=P[:,1]+P[:,3]; Z=P[:,2]+P[:,3]
        for nm,q,t in(("subject present",S,(y==1)|(y==3)),("shift present",Z,(y==2)|(y==3))):
            for thr in(.5,.8): m=k&(q>=thr); m2=k&(q<=1-thr); print(f"   {nm}: said yes at {thr}: right {np.mean(t[m]):.2f} (n {m.sum()}); said no: right {np.mean(~t[m2]):.2f} (n {m2.sum()})")
        for c in range(4): m=k&(P[:,c]>=.8); print(f"   label {CL[c]} at .8: right {np.mean(y[m]==c) if m.any() else float('nan'):.2f} (n {m.sum()} of {k.sum()})")
        for c in range(4): print("   median",CL[c],dict(zip(FN,np.median(F[k&(y==c)],0).round(3).tolist())))
    return F,y,bk,P,k
if __name__=="__main__":
    for r in ROWS: report(r)
