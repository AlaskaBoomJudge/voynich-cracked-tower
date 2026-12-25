# last sign -> first sign: within line, across line end, across a drawing; minus page-kept shuffles; equal sample size
from common import *
rng=np.random.default_rng(1)
def pairs(V):
    P={"in":[],"line":[],"draw":[],"first":[],"lastp":[]}
    for i,l in enumerate(V):
        w=l.words; n=len(w)
        for k in range(n-1):
            if w[k] and w[k+1]:
                q=(l.page,w[k][-1],w[k+1][0]); 
                if k in l.gap: P["draw"].append(q)
                else:
                    P["in"].append(q)
                    if k==0 and not l.first: P["first"].append(q)
                    if k==n-2: P["lastp"].append(q)
        if i+1<len(V):
            m=V[i+1]
            if m.page==l.page and m.para==l.para and not m.first and w[-1] and m.words[0]: P["line"].append((l.page,w[-1][-1],m.words[0][0]))
    return P
def mi(a,b):
    A,B=a.max()+1,b.max()+1; t=np.bincount(a*B+b,minlength=A*B).reshape(A,B)/len(a); x=t.sum(1,keepdims=True)*t.sum(0,keepdims=True); m=t>0
    return (t[m]*np.log2(t[m]/x[m])).sum()
def ex(Q,reps=40):
    pg=np.unique([q[0] for q in Q],return_inverse=True)[1]; a=np.unique([q[1] for q in Q],return_inverse=True)[1]; b=np.unique([q[2] for q in Q],return_inverse=True)[1]
    o=mi(a,b); s0=np.argsort(pg,kind="stable"); v=[]
    for _ in range(reps):
        s=np.lexsort((rng.random(len(pg)),pg)); c=np.empty_like(b); c[s0]=b[s]; v.append(mi(a,c))
    return 1000*(o-np.mean(v)),1000*np.std(v)
def sub(Q,n): return Q if len(Q)<=n else [Q[i] for i in rng.choice(len(Q),n,replace=False)]
def row(name,V):
    P=pairs(V); n=len(P["line"]); s=f"{name:14s}"
    if n<150: return
    e,_=ex(P["in"]); 
    x=[ex(sub(P["in"],n),15)[0] for _ in range(12)]; c,sd=ex(P["line"],200)
    # page bootstrap for the line-end figure
    by=collections.defaultdict(list); [by[q[0]].append(q) for q in P["line"]]; K=list(by)
    s+=f"in {e:5.0f} (n {len(P['in'])}) | in, cut to same n {np.mean(x):5.0f}+/-{np.std(x):3.0f} | over line end {c:5.0f} (null sd {sd:3.0f}, z {c/sd:+4.1f}, n {n})"
    for k in("draw","first","lastp"):
        if len(P[k])>=150: a,b=ex(P[k],100); s+=f" | {k} {a:4.0f} (sd {b:2.0f}, n {len(P[k])})"
    print(s,flush=True)
for nm,f in(("ZL",ZL),("IT",IT)):
    V=voy(f)
    row(nm+" B",[l for l in V if l.lang=="B"]); row(nm+" A",[l for l in V if l.lang=="A"])
    for h in "123": row(nm+" hand "+h,[l for l in V if l.hand==h])
    row(nm+" B nocomma",[l for l in voy(f,False) if l.lang=="B"])
W=widths(voy(ZL))
print("-- handwritten cookbooks, own lines")
for b in BOOKS: row(b,corema(b))
print("-- print, wrapped to Voynich line widths")
for t,f in TEXTS.items(): row(t,wrap(words_of(f)[:35000],W))
print("-- generators, own lines")
for t,f in GEN.items(): row(t,own(f))
