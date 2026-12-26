import sys; sys.path.insert(0,"twins/text")
from lib import *; import time
for n in("frederick","salamanca","vienna","IT"):
    T=text(n); c=counts(T); print(n,len(T),"pages",sum(len(l[0]) for p in T for l in p[5]),"words",len({p[1] for p in T}),"sheets",c.most_common(34),flush=True)
T=text("latin"); rng=np.random.default_rng(0)
for a,b in(("e","i"),("b","p"),("u","o"),("m","n")):
    t=time.time(); U=Uses(T,a,b); print(a,b,{k:round(v,3) for k,v in score(U).items()},round(time.time()-t,1))
U=Uses(T,"t","")
for k in KINDS:
    t=time.time(); V=U.with_y(plant(U,k,.36,rng)); print(k,{k:round(v,3) for k,v in score(V).items()},round(time.time()-t,1),flush=True)
