"""Rescore the long search's current sets on 20 fresh fitting texts, take the best, judge it on the study's judging half. evalfit.py group seed"""
import sys; av=sys.argv[:]; sys.argv=["x",av[1],av[2],"0"]
from longfit import *
from score import *
if __name__=="__main__":
    o=json.load(open(ROOT/f"copying/attack/long_{g}_{seed}.json")); q=[7000000+r for r in range(20)]
    c=[o["params"]] if "params" in o else o["best"][:5]; f=sorted((loss(p,q),i) for i,p in enumerate(c)); par=c[f[0][1]]; print(g,"generation",o.get("gen","end"),"fitting loss",[round(x,1) for x,_ in f],"study",[round(json.load(open(ROOT/f"copying/fit_{g}_{x}.json"))["loss"],1) for x in (11,12)]); print({k:round(v,2) for k,v in par.items()}); print({k:round(v,1) for k,v in loss(par,q,True).items() if v>2})
    ref=reference(tr); r,e=jk(units(g,te),ref); X=[both(leaves(base.vs.Scribe(ex,par,random.Random(9000+i)).write(te)),ref,i) for i in range(40)]; t=table(r,e,X); print(summary(t)); print({k:round(v[4],1) for k,v in t.items() if abs(v[4])>=2})
