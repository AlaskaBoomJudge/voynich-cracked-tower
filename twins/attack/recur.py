"""Does a WORD keep its shape on a page? Pairs of places on one page: agreement of the leftover (shape minus what neighbors, place, page-average expect).
same = both places have the same frame; other = different frame but same sign before and after. One letter with a page mood: same = other. Word matters: same > other.
Null: shapes redrawn from the base plus a page mood of the size seen."""
from own import *
from lib import text
from fakes import MK
from multiprocessing import Pool
def stat(u,y,e,near=None):
    p=sg(e); z=(y-p)/np.sqrt(p*(1-p)); G=defaultdict(list); A=defaultdict(list)
    for i in range(u.n): G[u.page[i],u.fr[i]].append(i); A[u.page[i],u.k[2][i]].append(i)
    s=n=0.
    for v in G.values():
        q=z[v]; s+=q.sum()**2-(q**2).sum(); n+=len(v)*(len(v)-1)
    a=m=0.
    for v in A.values():
        q=z[v]; a+=q.sum()**2-(q**2).sum(); m+=len(v)*(len(v)-1)
    # take the same-frame pairs that also share neighbors out of 'other'
    H=defaultdict(list)
    for i in range(u.n): H[u.page[i],u.fr[i],u.k[2][i]].append(i)
    for v in H.values():
        q=z[v]; a-=q.sum()**2-(q**2).sum(); m-=len(v)*(len(v)-1)
    return s/n,a/max(m,1),int(n/2)
def base(u,y): # base without page term, all data (few numbers against many uses)
    e=np.full(u.n,lo(y.mean())); tr=np.ones(u.n,bool)
    for _ in range(3):
        for k in u.k: e,_=step(e,y,k,tr,1.)
    return np.clip(e,-5,5)
def adjacent(u,y,e): # same frame in neighboring words (same line, next word)
    p=sg(e); z=(y-p)/np.sqrt(p*(1-p)); o=[]
    for i in range(u.n-1):
        a,b=u.R[i],u.R[i+1]
        if a[5]==b[5] and a[10]==b[10] and b[11]-a[11]==1 and a[8]==b[8]: o.append(z[i]*z[i+1])
    return (np.mean(o) if o else np.nan),len(o)
def go(a):
    t,x,y_=a; u=U(MK[t]() if t in MK else text(t),x,y_); y=u.y; e=base(u,y); s,o,n=stat(u,y,e); ad=adjacent(u,y,e); r=np.random.default_rng(0)
    # page mood with the spread that reproduces 'other', then what 'same' would be
    best=None
    for sd in(0,.2,.4,.6,.8,1.,1.3):
        v=[]
        for i in range(6):
            m=r.normal(0,sd,u.page.max()+1)[u.page]; yy=(r.random(u.n)<sg(e+m)).astype(float); v.append(stat(u,yy,base(u,yy)))
        q=np.mean([w[1] for w in v]); 
        if best is None or abs(q-o)<abs(best[1]-o): best=(sd,q)
    N=[]
    for i in range(40):
        m=r.normal(0,best[0],u.page.max()+1)[u.page]; yy=(r.random(u.n)<sg(e+m)).astype(float); w=stat(u,yy,base(u,yy)); N.append(w[0]-w[1])
    return f"{t:16s} {nm(x,y_):8s} same word {s:.3f} ({n} pairs)  other words {o:.3f}  difference {s-o:+.3f}; if only page mood {np.mean(N):+.3f} [{np.percentile(N,2.5):+.3f},{np.percentile(N,97.5):+.3f}]; next-door same word {ad[0]:.2f} (n {ad[1]})"
if __name__=="__main__":
    j=[(t,a,b) for t in("ZL","IT") for a,b in PAIRS[:5]]+[("latin","e","i"),("latin","r","s"),("chain1 of Latin","e","i"),("slots, leaning","t","k")]+[(t,a,b) for t in("Naibbe","selfcopy","contest letter_chain","contest jackdaw","contest markelov") for a,b in PAIRS[:3]]
    with Pool(3) as p:
        for r in p.imap(go,j): print(r,flush=True)
