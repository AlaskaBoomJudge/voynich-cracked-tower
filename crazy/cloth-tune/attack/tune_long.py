"""Frozen near-doubles test at full size, with practice (tune plants must be found by the same chance)."""
import sys,time
from tune_atk import *
import tunes
N=(("near",5,None),("near, 0-edit neighbours fixed",5,0),("near, 0-1 edit fixed",5,1))
H=(N[0],N[2]);t=time.time();part=sys.argv[1]
c=lambda P:[dict(p,L=p["lines"],end=[0]*len(p["lines"])) for p in P];un=lambda P:[dict(p,lines=p["L"]) for p in P]
if part=="p":
    r=random.Random(8)
    for h in "31":
        V=voy("ZL",h);print("share of words frozen at 0-1 edit, scribe",h,round(sum(len(frozen(p,1)) for p in V)/sum(len(l) for p in V for l in p["L"]),3))
        for q in(.05,.1): show(f"scribe {h} habit fake, {q:.0%} tune",test(c(tunes.mixed(un(swap(V,r)),q,r)),80,1,H))
        for i in range(2): show(f"scribe {h} habit fake #{i}",test(swap(V,r),80,1,H))
else:
    for h in part:
        for f in("ZL","IT"): show(f"{f} scribe {h}",test(voy(f,h),200,11,N));print(f"({time.time()-t:.0f}s)",flush=True)
