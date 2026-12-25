import sys,time,pickle; from core import *
f,mode=sys.argv[1],sys.argv[2]; t=time.time()
s=Txt(load(f),simple=mode=="simple",wide=mode=="wide"); print(f,mode,"lines",s.n,"words",s.N,"kinds",len(s.V),"groups",dict(Counter(s.strat)),round(time.time()-t))
s.lucky(100 if mode=="main" else 40,20 if mode=="main" else 8); T=s.score(); E=s.E(T)
i,j,d=s.pairinfo; top=np.argsort(-d)[:4000]; mate={}
for z in top:
    for a,b in((s.li[i[z]],s.li[j[z]]),(s.li[j[z]],s.li[i[z]])): mate.setdefault(int(a),(int(b),float(d[z])))
NE=np.array([s.E(s.R[b]) for b in range(20)])
pickle.dump(dict(L=s.L,T=T,E=E,NE=NE,unit=[s.units[u] for u in s.uarg],home=[s.gs[g] for g in s.farg],mate=mate,hap=s.hap,z=s.z,bits=s.own,li=s.li,pad=s.pad,strat=s.strat),open(f"weirdlines/res_{f}_{mode}.pkl","wb"))
for m in(1,.1): print("lines with E<=",m,"Voynich",(E<=m).sum(0),"lucky mean",(NE<=m).sum(1).mean(0),"max",(NE<=m).sum(1).max(0))
print(round(time.time()-t),"s")
