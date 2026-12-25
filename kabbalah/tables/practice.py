from lib import *
h=sys.argv[1]; Y=yard(h); print("layout of scribe",h,flush=True); hi=0;ha=0
for n,w in {**Y,**{k:take(g()) for k,g in GEN.items()}}.items():
    r=run(w,h); print(row(n,r),flush=True)
    if n in Y: hi=max(hi,r[1]["zmax"]); ha=max(ha,r[0]["z"])

