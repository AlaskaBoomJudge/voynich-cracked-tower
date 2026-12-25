"""How big a share of block-written rows would the score miss? Real cut lines mixed with real paragraphs set as blocks; plus page-level spread and scribe pairs."""
from own import *
P=clean(read('IT')); g=np.random.default_rng(4); U=units(P)
pool={}
for p,v in P.items():
    cur=[];h='1' if v['h']=='1' else '23'
    for r in v['rows']+[None]:
        ok=r and r['P'] and len(r['seg'])==1 and len(r['z'][0])>=4
        if not ok or r['new']:
            if len(cur)>1: pool.setdefault(h,[]).append(cur)
            cur=[]
        if ok: cur.append(r['z'][0])
def draw(kind,h):
    while 1:
        z=pool[h][g.integers(len(pool[h]))]
        if kind=='a':
            f=g.uniform(.3,.6); c=[]
            for r in z: i=min(max(round(f*len(r)),1),len(r)-2); c.append((r[:i],r[i+1:]))
        else:
            k=len(z)//2
            if k<2: continue
            c=list(zip(z[:k],z[k:2*k]))
        return [('',0,(*a,*b),2,1,0) for a,b in zip(c,c[1:])]
def sample(f,n):
    out=[]
    for h,m in n.items():
        o=[]
        while len(o)<m: o+=draw('b' if g.random()<f*1.0 else 'a',h)
        out+=o[:m]
    return out
for name,hand,n in (('all plant pages',None,{'1':265,'23':97}),('scribe 1',('1',),{'1':265}),('scribe 2',('2',),{'23':67})):
    obs=sc(units(P,hand=hand)); print(name,'observed S',obs[0].round(3),'gap',obs[1].round(3))
    for f in (0,.2,.3,.4,.5,.7,1): 
        X=np.array([sc(sample(f,n))[:2] for _ in range(400)]); print('  chance a stretch is blocks',f,'S mean',X[:,0].mean().round(3),'share of draws with S at least as high as observed',np.mean(X[:,0]>=obs[0]).round(3),'as low',np.mean(X[:,0]<=obs[0]).round(3),flush=True)
# spread between pages: does any page look like blocks more than chance allows?
def val(A):
    z=[(A[0][-1],A[1][0],1),(A[1][-1],A[2][0],1)]+([(A[0][-1],A[2][0],-1)] if len(A[0])>1 and len(A[2])>1 else [])+([(A[1][-1],A[3][0],-1)] if len(A[1])>1 and len(A[3])>1 else [])
    return [s*a*b for a,b,s in z if a is not None and b is not None]
by={}
for u in U: by.setdefault(u[1],[]).extend(val(u[2]))
al=np.concatenate(list(by.values())); sd=al.std(); t={p:(np.mean(x)-al.mean())/(sd/len(x)**.5) for p,x in by.items() if len(x)>=8}
print('pages',len(t),'spread of page scores in expected units (1 = no real differences)',np.std(list(t.values())).round(2),'lowest',[(p,round(t[p],1),len(by[p])) for p in sorted(t,key=t.get)[:6]],'f34r',t.get('f34r'))
