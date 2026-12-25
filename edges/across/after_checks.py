"""Checks made after seeing the result."""
from score import *
rng=np.random.default_rng(1)
for deg in (1,3):
    P=clean(load('IT'),deg); s=full([u[2] for u in units(P,lambda p,v:v['sec']=='H')]); print('after seeing: page surface degree',deg,s.round(3))
P=clean(load('IT'))
for lo,hi in ((0,60),(60,110),(110,2000)):
    U=[]
    for p,h,V in layout(P):
        for u,(a,b) in zip([x for x in units({p:P[p]},lambda *_:1)],V):
            if lo<=(a['gap']+b['gap'])/2<hi:U.append(u)
    print('gap px',lo,hi,len(U),full([u[2] for u in U]).round(3),boot(U,rng,800)[:,1].round(2))
