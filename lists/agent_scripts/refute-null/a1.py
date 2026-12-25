from lib import *
import time
for nm in ("ZL","IT","RF"):
    for j in (False,True):
        S=stretches(nm,join=j); o,B=bootpages(linegap(S)); print(nm,"commas "+("joined" if j else "split"),len({s.page for s in S}),sum(len(s.w) for s in S),len(S),"  ".join(f"{g+1}: {fmt(o[g],B[:,g])}" for g in range(6)),"2-1:",fmt(o[1]-o[0],B[:,1]-B[:,0]),"2-3:",fmt(o[1]-o[2],B[:,1]-B[:,2]),flush=True)
S=stretches(); print(collections.Counter(len(s.w) for s in S)); 
for lg in "AB":
    s=stretches(lang=lg); o,B=bootpages(linegap(s)); print(lg,len({x.page for x in s}),"  ".join(f"{g+1}: {fmt(o[g],B[:,g])}" for g in range(6)))
# what carries it: features
F={"identical":lambda a,b:float(a==b),"same first unit":lambda a,b:float(units(a)[0]==units(b)[0]),"same last unit":lambda a,b:float(units(a)[-1]==units(b)[-1]),"same first2":lambda a,b:float(units(a)[:2]==units(b)[:2]),"same last2":lambda a,b:float(units(a)[-2:]==units(b)[-2:]),"len diff":lambda a,b:-abs(len(a)-len(b)),"like, different first and last":lambda a,b:like(a,b)*(units(a)[0]!=units(b)[0] and units(a)[-1]!=units(b)[-1]),"tall both same":lambda a,b:float(bool(re.search("[ktpf]",a))==bool(re.search("[ktpf]",b)))}
for k,f in F.items():
    o,B=bootpages(linegap(S,f=functools.lru_cache(None)(f))); print(f"{k:32s}","  ".join(f"{g+1}: {fmt(o[g],B[:,g])}" for g in range(6)))
