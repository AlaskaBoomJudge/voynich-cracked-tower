"""Track first and last eligible k/t and ch/sh across consecutive lines."""
from readers import *
def slim(para,H,join=False):
    return [[(i,h,w) for i,w in enumerate(r.words(not join)) if ok(w) and (h:=parse(w)[1]) in H] for r in para]
def comparisons(ps,H,kind,n=1999,join=False):
    # Compare intact rows in their original paragraph. Empty slots are fixed.
    # Where conditioned on >=2 events, keep that qualification fixed.
    rng=np.random.default_rng(382)
    raw=np.zeros((n+1,4));N=0;pairs=Counter();lastwin=0;total=0
    for para in ps:
        if kind=='core':para=para[1:-1]
        if kind in ('later','multiple'):para=para[1:]
        if len(para)<2:continue
        rows=slim(para,H,join)
        rows=[(j,k[0][1],k[-1][1]) for j,k in enumerate(rows) if len(k)>=(2 if kind=='multiple' else 1)]
        if len(rows)<2:continue
        adjacent=np.diff([r[0] for r in rows])==1
        if not adjacent.any():continue
        a=np.array([r[1]==H[0] for r in rows]);b=np.array([r[2]==H[0] for r in rows])
        m=len(a);N+=sum(adjacent)
        first=np.zeros((n+1,m),bool);last=first.copy()
        first[0]=a;last[0]=b
        z=rng.random((n,m)).argsort(1)
        first[1:]=a[z];last[1:]=b[z]
        for k,(u,v) in enumerate(((last,first),(first,last),(first,first),(last,last))):
            raw[:,k]+=((u[:,:-1]==v[:,1:])&adjacent).sum(1)
        conflict=(a[:-1]!=b[:-1])&adjacent
        total+=conflict.sum();lastwin+=((b[:-1]==a[1:])&conflict).sum()
        pairs.update((int(b[i]),int(a[i+1])) for i,x in enumerate(adjacent) if x)
    print(H,kind,'join',join,'N',N,'conflict last win',lastwin,'/',total)
    if not N:return
    for name,r in zip(('last-first','first-last','first-first','last-last','direction'),[*raw.T,raw[:,0]-raw[:,1]]):
        print(' %-12s %4d expected %6.1f delta %+.2f pp p+ %.4f p- %.4f'%(name,r[0],r[1:].mean(),100*(r[0]-r[1:].mean())/N,np.mean(r>=r[0]),np.mean(r<=r[0])))
def audit(ps,H):
    # Include all ordinary continuations, comparing starts with the immediately
    # preceding row in the same paragraph. Never use the end of the target row.
    cases=defaultdict(Counter)
    for p in ps:
        rows=slim(p,H)
        for j,(prev,cur) in enumerate(zip(rows,rows[1:])):
            if not prev or not cur:continue
            first=prev[0][1];last=prev[-1][1];guess=cur[0][1]
            for k in ['all','hand '+p[0].hand,'margin' if cur[0][0]==0 else 'inside','first row above' if j==0 else 'later','conflict' if first!=last else 'same']:
                cases[k][last,guess]+=1
    for k,c in cases.items():
        a,b=H
        print(' ',k,c.total(),*[c[u,v] for u in H for v in H],round((c[a,a]+c[b,b])/c.total(),3))
if __name__=='__main__':
    for code in sources:
        ps=paragraphs(records(code));print(code)
        for H in (HEADS[:2],HEADS[2:]):
            for kind in (('all','later','core','multiple') if code=='ZL' else ('later',)):
                comparisons(ps,H,kind)
            if code=='ZL':
                comparisons(ps,H,'later',join=True)
                audit(ps,H)
