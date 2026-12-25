# passages that come back (4 same words within 6 slots, same alignment, any later place) and exact 4-word runs
import sys
from common import *
rng=np.random.default_rng(2)
def loose(w): return re.sub("i+","i",re.sub("e+","e",w))
def ids(w): return np.unique(np.array(w),return_inverse=True)[1]
def places(x):
    """distinct places (non-overlapping 6-slot stretches) that return somewhere with >=4 of 6 the same"""
    n=len(x); o=np.argsort(x,kind="stable"); y=x[o]; I=[];D=[]
    b=np.flatnonzero(np.r_[True,y[1:]!=y[:-1],True])
    for s,e in zip(b[:-1],b[1:]):
        p=o[s:e]; m=len(p)
        if m<2: continue
        a,c=np.triu_indices(m,1); d=p[c]-p[a]; k=d>=6; I.append(p[a][k].astype(np.int32)); D.append(d[k].astype(np.int32))
    if not I: return 0
    I=np.concatenate(I);D=np.concatenate(D); key=D.astype(np.int64)*n+I; key.sort(); D=key//n; I=key%n
    k=(D[3:]==D[:-3])&(I[3:]-I[:-3]<=5); hit=np.unique(I[:-3][k]); c=0; last=-9
    for h in hit:
        if h>=last+6: c+=1; last=h
    return c
def runs(x,k=4):
    g=collections.Counter(tuple(x[i:i+k]) for i in range(len(x)-k+1)); return 1000*sum(v for v in g.values() if v>1)/len(x)
def longest(x):
    k=2
    while runs(x,k)>0: k+=1
    return k-1
def pairs2(x): 
    g=collections.Counter(zip(x[:-1],x[1:])); return sum(v for v in g.values() if v>1)
def row(name,w,page,reps=20,n=10000):
    x=ids(w[:n]); pg=np.array(page[:n]); pg=np.unique(pg,return_inverse=True)[1]; s0=np.argsort(pg,kind="stable")
    o=(places(x),runs(list(x)),pairs2(list(x))); L=longest(list(x)); N=[]
    for _ in range(reps):
        y=np.empty_like(x); y[s0]=x[np.lexsort((rng.random(len(x)),pg))]; y=y; N.append((places(y),runs(list(y)),pairs2(list(y))))
    N=np.array(N); m=N.mean(0); s=N.std(0)
    print(f"{name:26s} n {len(x):5d} returning places {o[0]:4d} vs {m[0]:6.1f}+/-{s[0]:4.1f} (x{(o[0]+.5)/(m[0]+.5):5.2f}) | 4-runs/1000 {o[1]:5.1f} vs {m[1]:4.1f} | longest {L:2d} | repeated pairs x{o[2]/m[2]:.2f}",flush=True)
def flat(V): 
    w=[(x,l.page) for l in V for x in l.words if x]; return [a for a,_ in w],[b for _,b in w]
for nm,f in(("ZL",ZL),("IT",IT)):
    V=voy(f)
    for t,S in(("A",[l for l in V if l.hand=="1"]),("B hand2",[l for l in V if l.hand=="2"]),("B baths",[l for l in V if l.hand=="2" and l.sec in"BT"]),("B hand3 recipes",[l for l in V if l.sec=="S" and l.lang=="B"])):
        w,p=flat(S); row(f"{nm} {t}",w,p); row(f"{nm} {t} loose",[loose(x) for x in w],p)
print("-- cookbooks")
for b in BOOKS:
    w,p=flat(corema(b))
    if len(w)>5000: row(b,w,p)
    if len(w)>9000: w,p=flat(corema(b,True)); row(b+" as written",w,p)
print("-- print")
for t,f in TEXTS.items(): w=words_of(f)[:10000]; row(t,w,[i//200 for i in range(len(w))])
print("-- generators")
for t,f in GEN.items(): w,p=flat(own(f)); row(t,w,p)
# planted: how many inserted varied copies are found
V=voy(ZL); w,p=flat([l for l in V if l.hand=="3"]); base=places(ids(w[:10000])); w=w[:10000]
for k in(20,60):
    r=[]
    for _ in range(5):
        y=list(w)
        for _ in range(k):
            i=int(rng.integers(0,9990)); j=int(rng.integers(0,9990)); seg=y[i:i+8]
            for q in rng.choice(8,2,replace=False): seg[q]=y[int(rng.integers(0,9990))]
            y[j:j+8]=seg
        r.append(places(ids(y))-base)
    print("planted",k,"copies of 8 words with 2 changed -> extra places",r)
