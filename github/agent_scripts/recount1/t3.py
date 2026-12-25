# first sign of a line against the first sign of the line k below, null: lines re-dealt inside the page
from common import *
rng=np.random.default_rng(3)
def go(name,V,pos=0,reps=500,lags=(1,2,3),drop=True,inner=lambda w:w[0]):
    pg=collections.defaultdict(list)
    for l in V:
        w=l.words
        if len(w)<4: x=None
        else:
            u=w[pos]; x=inner(u) if u else None
        if drop and l.first: x=None
        pg[l.page].append(x)
    ids={}; arr=[np.array([ids.setdefault(x,len(ids)+1) if x else 0 for x in p]) for p in pg.values()]
    def cnt(A):
        r=[]
        for k in lags:
            s=n=0
            for a in A:
                if len(a)>k: m=(a[k:]>0)&(a[:-k]>0); n+=m.sum(); s+=((a[k:]==a[:-k])&m).sum()
            r+=[s,n]
        return np.array(r)
    o=cnt(arr); N=[]
    for _ in range(reps):
        B=[]
        for a in arr: b=a.copy(); i=np.flatnonzero(a>0); b[i]=a[rng.permutation(i)]; B.append(b)
        N.append(cnt(B)[::2])
    N=np.array(N); m,s=N.mean(0),N.std(0)
    print(f"{name:26s}"+" | ".join(f"lag {k}: {o[2*i]:4d} of {o[2*i+1]:4d}, exp {m[i]:6.1f} (x{o[2*i]/max(m[i],1e-9):.2f}, z {(o[2*i]-m[i])/max(s[i],1e-9):+5.1f})" for i,k in enumerate(lags)),flush=True)
if __name__=="__main__":
    for nm,f in(("ZL",ZL),("IT",IT)):
        V=voy(f)
        go(nm+" all",V); go(nm+" all, openings kept",V,drop=False)
        for g in"AB": go(nm+" "+g,[l for l in V if l.lang==g])
        for h in"123": go(nm+" hand "+h,[l for l in V if l.hand==h])
        go(nm+" word 2",V,1); go(nm+" word 3",V,2); go(nm+" last word",V,-1)
        go(nm+" last sign",V,-1,inner=lambda w:w[-1])
        go(nm+" first word entire",V,0,inner=lambda w:w)
        # line start stripped of a likely added first sign: second sign
        go(nm+" 2nd sign of word 1",V,0,inner=lambda w:w[1] if len(w)>1 else None)
        C=collections.defaultdict(lambda:[0,0]); 
    print("-- cookbooks, own lines"); tot=[]
    for b in BOOKS: 
        C=corema(b); [setattr(l,"page",b+l.page) for l in C]; tot+=C
        if len(C)>800: go(b,C)
    go("16 cookbooks together",tot); go("  word 2",tot,1)
    W=widths(voy(ZL)); print("-- print, wrapped")
    for t,f in TEXTS.items(): go(t,wrap(words_of(f)[:35000],W))
    print("-- generators"); 
    for t,f in GEN.items(): go(t,own(f))
