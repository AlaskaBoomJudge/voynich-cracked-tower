"""Compare longer matches across sheet halves with matches expected from their parts.
For ABC shuffle the suffix among windows sharing B. For ABCD use BC as the pivot.
For ABCDE use C as the pivot, preserving both three-word halves.
"""
from restore import *
from controls_test import datasets
import controls
def stream(ps,layout,n,stage):
    for p,wordrows in zip(ps,layout):
        for r,ts in zip(p,wordrows):
            seq=[coarse(w,stage) if ok(w) else '' for w in ts]
            for j in range(len(seq)-n+1):
                z=tuple(seq[j:j+n])
                if all(z):yield z,(r.page,r.locus,j+1,' '.join(ts[j:j+n])),(fold[r.page],r.hand,r.section,j==0,j+n==len(seq))
def overlaps(u,v):
    # Sum products of occurrence counts for shared keys, and number of distinct shared keys.
    a,c=np.unique(u,return_counts=True);b,d=np.unique(v,return_counts=True)
    idx=np.searchsorted(a,b);mask=idx<len(a);j=np.flatnonzero(mask)
    j=j[a[idx[j]]==b[j]]
    return c[idx[j]]@d[j],len(j)
def compare(rec,n,reps=299,strict=True,save=None):
    rng=np.random.default_rng(111)
    ids={};right={};half=[];a=[];b=[];groups=defaultdict(list);passages=defaultdict(list)
    cut=(n-1)//2
    for z,loc,key in rec:
        group=(key if strict else key[:3],z[cut:n-cut])
        groups[group].append(len(half));half.append(key[0])
        a.append(ids.setdefault(z[:-cut],len(ids)))
        b.append(right.setdefault(z[-cut:],len(right)))
        if save and n>=4:passages[z].append(loc)
    if save and n>=4:
        for z,vs in passages.items():
            if len(set(fold[p] for p,_,_,_ in vs))<2:continue
            for p,l,j,s in vs:save.writerow([n,' '.join(z),p,l,j,fold[p],s])
    a=np.array(a,dtype=np.int64)*len(right);b=np.array(b);half=np.array(half)
    # Store interchangeable tails by group in one array for each shuffle.
    ix=np.concatenate([vals for vals in groups.values() if len(vals)>1])
    gid=np.repeat(np.arange(len(groups)),[len(v) if len(v)>1 else 0 for v in groups.values()])
    y=np.copy(b);vals=[];u=half==0;v=~u
    for step in range(reps+1):
        if step:y[ix]=b[ix[np.argsort(gid+rng.random(len(ix)))]]
        z=a+y;vals.append(overlaps(z[u],z[v]))
    vals=np.array(vals)
    print(n,'strata',int(strict),'n',len(a),'movable',len(ix),'pairs/types',end=' ')
    for col in vals.T:
        print('%d vs %.2f [%.0f,%.0f] p+%.4f p-%.4f'%(col[0],col[1:].mean(),*np.quantile(col[1:],[.025,.975]),np.mean(col>=col[0]),np.mean(col<=col[0])),end=' ')
    print()
def alternative(ps,words):
    src=iter(words)
    return [[[next(src) for t in r.tokens] for r in p] for p in ps]
def main():
    ps=paragraphs(records('ZL'));layout=[[r.tokens for r in p] for p in ps]
    with (root/'four.csv').open('w',newline='') as f:
        wr=csv.writer(f);wr.writerow(['length','skeletons','page','locus','word','half','text'])
        for k in (0,1,4):
            print('ZL stage',k)
            for n in (3,4,5):
                rec=list(stream(ps,layout,n,k))
                compare(rec,n,499,save=wr if k==4 else None)
                if k==4:compare(rec,n,299,strict=False)
    for code,join in [('ZL',True),('IT',False),('RF',False)]:
        pp=paragraphs(records(code));ls=[[r.words(not join) for r in p] for p in pp]
        print(code,'join',join,'deep')
        for n in (3,4,5):compare(list(stream(pp,ls,n,4)),n,199)
    for name,ls in datasets():
        if name in ('ZL','cite2','cite3'):continue
        print(name,'deep')
        for n in (3,4):compare(list(stream(ps,ls,n,4)),n,199)
    for name,words in [('Latin Pliny',controls.pliny()),('Italian',controls.italian())]:
        if len(words)<34367:continue
        print(name,'raw')
        ls=alternative(ps,words)
        for n in (3,4,5):compare(list(stream(ps,ls,n,0)),n,199)
if __name__=='__main__':main()
