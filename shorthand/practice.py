"""Noise and planted effects. No Voynich fact is scored here."""
import time,json
from texts import *
from facts import facts,NAMES
from recipes import *
import numpy as np
D=[];out={}
t=time.time()
for b in BK:
    f=[facts(pour(q))[0] for q in spots(book(b))]; out[b]=np.nanmean(f,0); D.append(f[0]-f[1]); print(b,round(time.time()-t),flush=True)
for k in list(SCR)[:1]+list(SCR)[3:]:
    f=[facts(q)[0] for q in scr(k)]; out[k]=np.nanmean(f,0); D.append(f[0]-f[1]); print(k,round(time.time()-t),flush=True)
s=np.sqrt(np.nanmean(np.array(D)**2,0))/2
json.dump(dict(noise=s.tolist(),books={k:v.tolist() for k,v in out.items()}),open("shorthand/noise.json","w"))
P={"start":dict(start=1),"end":dict(end=1),"copy .3":dict(copy=.3),"join":dict(join=1),"shuffled in line":dict(mix=1),"build":dict(build=1)}
Z={}
for b in ("Platearius","Colours"):
    base=[pour(q) for q in spots(book(b))]; f0=np.nanmean([facts(q)[0] for q in base],0)
    for n,x in P.items(): Z[b,n]=(np.nanmean([facts(extra(q,x))[0] for q in base],0)-f0)/s
    C3=shorten(book(b),dict(S=(3,))); Z[b,"cut to 3"]=(np.nanmean([facts(pour(q))[0] for q in spots(C3)],0)-f0)/s
print(f"{'':26s}{'noise':>8s} "+" ".join(f"{k[:11]:>11s}" for k in out)); 
for i,n in enumerate(NAMES): print(f"{n:26s}{s[i]:8.3f} "+" ".join(f"{v[i]:11.3f}" for v in out.values()))
print("\nplanted: change in units of noise"); print(f"{'':26s}"+" ".join(f"{b[:4]+' '+n:>21s}" for b,n in Z))
for i,n in enumerate(NAMES): print(f"{n:26s}"+" ".join(f"{v[i]:21.1f}" for v in Z.values()))
