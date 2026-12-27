from wbase import *
for s in ("ZL","IT"):
    T=text(s); print(s,len(T),"lines",len({x[:3] for x in T}),Counter(c for x in T for c in x[5]).most_common(26)); print(np.nanmean([val(x[5]) for x in T],0).round(3))
    X,_=prof(pairs(T,(0,1))); print(np.corrcoef(place(X),[u["an"] for u in SH])[0,1]); p=[np.argsort(np.argsort(place(prof(pairs(T,(h,)))[0]))) for h in (0,1)]; print("half orders rank r",np.corrcoef(*p)[0,1],"moved",(p[0]!=p[1]).sum(),abs(p[0]-p[1]).max())
