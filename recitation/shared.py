"""Test orientation agreement of recurring neighbors across the three best represented hands."""
from test_order import *
from scaling import start,end
def prepare(hand,code,join,ids):
    ts=[];ps=[];roles=[];gs=[];sheet=set()
    for r,g,first in rows(hand,code,join):
        gs+=g;sheet.add(meta[r.page]['sheet'])
        for i,s in enumerate(g):
            for j,w in enumerate(s):
                ts.append(w);ps.append(r.page)
                roles.append(('open' if first else 'start') if not i and not j else 'resume' if not j else 'stop' if i+1<len(g) and j==len(s)-1 else 'end' if j==len(s)-1 else 'second' if not i and j==1 else 'inside')
    h=[(start(w),end(w)) for w in ts]
    groups={k:encode(list(zip(*cols))) for k,cols in [('page_role',(ps,roles)),('edges_role',(h,roles)),('page_edges',(ps,h)),('all',(ps,h,roles))]}
    maps=np.array([[ids.setdefault(f(w),len(ids)) for w in ts] for f in (str,core)])
    return maps,index_layout(gs)[1],groups,sheet
def aggregate(x,e,n):
    a,b=x[e],x[e+1];mask=a!=b
    key=np.minimum(a,b)*n+np.maximum(a,b)
    u,index,total=np.unique(key[mask],return_inverse=True,return_counts=True)
    sign=np.bincount(index,weights=np.sign(b[mask]-a[mask]))
    return u,np.sign(sign),total
def agree(left,right):
    k,i,j=np.intersect1d(left[0],right[0],assume_unique=True,return_indices=True)
    prod=left[1][i]*right[1][j]
    match=(prod+1)/2
    once=(left[2][i]==1)&(right[2][j]==1)
    return np.array([len(k),sum(prod>0),sum(prod<0),sum(prod==0),100*match.mean(),once.sum(),100*match[once].mean()])
def run(code='ZL',join=False,N=399):
    ids={};packs=[prepare(h,code,join,ids) for h in '123'];n=len(ids)
    rng=np.random.default_rng(294)
    print('source',code,join,'reps',N)
    for i,j in itertools.combinations(range(3),2):
        assert not (packs[i][3]&packs[j][3]),(i,j,packs[i][3]&packs[j][3])
    def evaluate(mode):
        counts=[]
        for maps,e,groups,_ in packs:
            if mode:
                g=groups[mode]
                maps=maps[:,np.argsort(g+rng.random(len(g)))[np.argsort(np.argsort(g,kind='stable'))]]
            counts.append([aggregate(x,e,n) for x in maps])
        return np.stack([agree(counts[i][f],counts[j][f]) for f in range(2) for i,j in itertools.combinations(range(3),2)])
    truth=evaluate(None)
    data=[(k,np.stack([evaluate(k) for _ in range(N)])) for k in ['page_role','edges_role','page_edges','all']]
    for j,name in enumerate(['literal12','literal13','literal23','core12','core13','core23']):
        print(name,'pairs, wins, losses, ties, %, once-n, once-%',truth[j].round(2))
        for mode,z in data:
            q=z[:,j];est=q[:,4]
            print(mode,'N %.1f rate %.2f [%.2f,%.2f] >= %.3f once %.2f'%(q[:,0].mean(),est.mean(),*np.percentile(est,[2.5,97.5]),(1+sum(est>=truth[j,4]-1e-8))/(N+1),q[:,6].mean()))
if __name__=='__main__':
    run()
    for c,j in [('ZL',True),('IT',False),('RF',False)]:run(c,j,99)
