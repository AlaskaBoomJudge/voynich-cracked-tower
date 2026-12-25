from ring import *
import time
for n in("1A","23B","all"):
    G=Group("ZL",n)
    for kind,kw in[("unrelated",dict(share=.9,K=4)),("unrelated",dict(share=.9,K=7)),("unrelated",dict(share=.6,K=7)),("wheel",dict(share=.9,K=4)),("wheel",dict(share=.7,K=12)),("gradient",{}),("drift",{}),("two",{}),("pagewise",{})]:
        for i in range(2):
            r=np.random.default_rng(i); t=time.time(); o=score(*G.make(kind,r,**kw),G.Z,G.sheets,r,cen=G.cen); S=o["S"]; print(n,kind,kw,"ring %.1f states %.1f K %d"%(o["ring"],o["states"],o["K"]),{k:round(v-S["cloud"]) for k,v in S.items()},"%.0fs"%(time.time()-t),flush=True)
