import sys,time
from fakes import *
for h in("1","23"):
    D=load("ZL",h); M=Maker(D); rng=np.random.default_rng(0); print("scribe",h,"tokens",M.N,"types",len(M.U),"Voynich neighbour likeness %.4f"%M.neigh(M.t),flush=True)
    for gam in(0,1,2,4):
        t0=time.time()
        for kind in("choose","alter"):
            lf=M.tune(kind,gam,rng); o,Es=M.make(kind,lf,gam,rng); print(gam,kind,"%.4f"%M.neigh(o),"%.0fs"%(time.time()-t0),flush=True)
