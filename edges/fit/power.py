import random,numpy as np,real,score
from voy import *; from practice import *
r=random.Random(3); rg=np.random.default_rng(1)
o,inf=build("ZL","3","S"); sh=shape(o,inf["med"])
for q in(.5,.7,1.0):
    Z=[one(sh,("selfcopy","seam","latin","italian")[i%4],3,inf,r,i,q=q) for i in range(20)]; a=np.array([z[0]["r"] for z in Z]); print("kind 3, splitting %.0f%% where room allows: mean %.3f, range %.3f to %.3f, found %.0f%%"%(100*q,a.mean(),a.min(),a.max(),100*np.mean([z[0]["p"]<.01 for z in Z])),flush=True)
for n in(785,2000):
    for nm in real.NAMES:
        pg,i=real.load(nm); T=score.table(pg,i["med"]); U=np.unique(T[:,0]); f=[];v=[]
        if len(T)<n*1.5: continue
        for k in range(40):
            p=rg.permutation(U); c=np.cumsum([np.sum(T[:,0]==x) for x in p]); keep=p[:np.searchsorted(c,n)+1]; t=T[np.isin(T[:,0],keep)]; z=score.full(t,{int(x):int(x) for x in keep},199,k); f.append(z["p"]<=.01); v.append(z["r"])
        print("%s cut to about %d lines: r %.3f (spread %.3f), found %.0f%%"%(nm,n,np.mean(v),np.std(v),100*np.mean(f)),flush=True)
