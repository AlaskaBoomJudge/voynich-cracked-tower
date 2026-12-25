"""Looked at afterwards (no marks): what drives scribe 2's first-sign circle; step score of the fitted wheels"""
from lib import *
import facts
t={h:Text(LAY[h][1],h) for h in "23"}; names=[x for x in "oClsaykdSq"]
for h in "23":
    w=np.array([x[0] for x in t[h].w]); il=t[h].line[:-1]==t[h].line[1:]; N=Counter(zip(w[:-1][il],w[1:][il])); print("scribe",h,"first sign to first sign inside lines, forward/back on scribe 2's circle:"," ".join(f"{a}>{b} {N[a,b]}/{N[b,a]}" for a,b in zip(names,names[1:]+names[:1])))
    f=sum(N[a,b] for a,b in zip(names,names[1:]+names[:1])); b=sum(N[b,a] for a,b in zip(names,names[1:]+names[:1])); print("  total",f,b)
    # only words in the middle of lines (from the 3rd word on, not the last)
    pos=np.arange(t[h].n)-np.r_[0,np.flatnonzero(np.diff(t[h].line))+1][t[h].line]; m=il&(pos[:-1]>=2)&np.r_[t[h].line[1:-1]==t[h].line[2:],False]; N=Counter(zip(w[:-1][m],w[1:][m])); print("  away from line starts and ends:",sum(N[a,b] for a,b in zip(names,names[1:]+names[:1])),sum(N[b,a] for a,b in zip(names,names[1:]+names[:1])))
K=dict(top=15,page=50,joinrule=True,start=True)
for h in "123":
    for s in(0,.1,.35): print(row(f"fitted, steps {s}",(anagrams(x:=Text(facts.fitted(h,1,step=s,**K),h),np.random.default_rng(0),100),steps(x,np.random.default_rng(0)),evenness(x,np.random.default_rng(0)))),"scribe",h,flush=True)
