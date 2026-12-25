"""Compare end-start coupling at increasing measured distances. Test gap markers separately."""
from coordinates import *
from breaks import edges,matrices
def entries(code='ZL',join=False):
    ed=list(edges(code,join));m={(e.page,e.locus,e.pos):e for e in ed if e.tag!='wrap'}
    key,W=matrices(ed)
    pages={e.page for e in ed if e.tag=='gap'}
    ds=list(dataset(code,join))
    for t in ds:
        e=m[t['page'],t['locus'],t['pos']];a,b=e.a,e.b
        assert (a,b,e.tag=='gap')==(t['a'],t['b'],t['marked'])
        t.update(on=int(e.page in pages),half=e.half,hand=e.hand,u=key[e.pair[0]],v=key[e.pair[1]],n=e.n,
            left=int(a.endswith('y')) if a.removesuffix('y').endswith(('r','l','s')) else -1,
            right=int(not b.startswith(('ch','sh'))) if b.startswith(('ch','sh','dch','dsh','ych','ysh','sch','ssh')) else -1,
            tall=int(spelling(b)=='bare') if spelling(b) else -1,q=int(b.startswith('qo')) if b.startswith(('o','qo')) else -1)
    return ds,W
def coeff(ds,W,group=lambda t:t['page']):
    # Exact mean of the shuffle with fixed marginals in each group, including self-pairings.
    by=defaultdict(list)
    for v in ds:by[group(v)].append(v)
    units=defaultdict(lambda:np.zeros(2))
    for k,vs in by.items():
        if len(vs)<2:continue
        u,v=np.array([(t['u'],t['v']) for t in vs]).T
        M=W[vs[0]['half']]
        x=np.bincount(u,minlength=len(M));y=np.bincount(v,minlength=len(M))
        gain=M[u,v].sum()-x@M@y/len(vs)
        units[meta[vs[0]['page']]['sheet']]+=np.array([len(vs),gain])
    return units
def compare(g,h=None):
    keys=sorted(set(g)|set(h or {}))
    x=np.array([[*g.get(k,(0,0)),*(h or {}).get(k,(1,0))] for k in keys])
    if not len(x):return 'no comparisons'
    boot=x[np.random.default_rng(488).integers(0,len(x),(5000,len(x)))].sum(1)
    boot=boot[(boot[:,0]>0)&(boot[:,2]>0)]
    def ratio(x):return x[...,1]/x[...,0]-x[...,3]/x[...,2]
    return '%4d %+.3f [%+.3f,%+.3f]'%(x.sum(0)[0],ratio(x.sum(0)),*np.quantile(ratio(boot),[.025,.975]))
def show(title,x,W):
    def freq(name):
        u=[t[name] for t in x if t[name]>=0]
        return '%s/%s'%(sum(u),len(u))
    g=coeff(x,W)
    print('%-16s %5d %9s %9s %9s %9s'%(title,len(x),*[freq(k) for k in ('left','right','tall','q')]),compare(g))
    return g
def run(code='ZL',join=False):
    ds,W=entries(code,join);on=[t for t in ds if t['on']]
    print(code,join,'n leftY rightDSY bare q n_scored excess 95% by sheet')
    print('only pages with gaps')
    split={}
    for label,a,b in [('plain',-100,100),('plain',-100,.1),('plain',.1,.2),('plain',.2,.3),('plain',.3,100),
                      ('gap',0,100),('gap',0,.5),('gap',.5,1),('gap',1,2),('gap',2,100),
                      ('small',0,1),('large',1,100)]:
        x=[v for v in on if v['marked']==int(label!='plain') and a<=v['distance']<b]
        split[label,a]=show(label+' '+str(a)+'-'+str(b),x,W)
    print('narrow - wide',compare(split['small',0],split['large',1]))
    # Compare wide to narrow after removing page mean. Count rates through narrow vs wide overlap windows too.
    for k in ('left','right','q'):
        g=defaultdict(lambda:np.zeros(2));n=0
        for p,rows in itertools.groupby(on,key=lambda t:t['page']):
            v=[t for t in rows if t[k]>=0 and t['marked']]
            A=[t[k] for t in v if t['distance']<1];B=[t[k] for t in v if t['distance']>=1]
            if not A or not B:continue
            u=len(A)*len(B)/(len(A)+len(B));n+=len(A)+len(B)
            g[meta[p]['sheet']]+=np.array([1,np.mean(B)-np.mean(A)])*u
        print('wide - narrow in page',k,'N',n,'sheets',len(g),'effective weight and rate',compare(g))
    print('all pages, ignoring markers')
    for a,b in [(-100,.1),(.1,.2),(.2,.3),(.3,.5),(.5,1),(1,100)]:
        show('all '+str(a)+'-'+str(b),[t for t in ds if a<=t['distance']<b],W)
    if code=='ZL' and not join:
        print('sensitivity')
        for label,f in [('4+ word match',lambda t:t['run']>=4),('Hand1',lambda t:t['hand']=='1'),('Hand2',lambda t:t['hand']=='2'),('interior',lambda t:1<t['pos']<t['n']-1)]:
            print(label)
            for a,b in [(0,1),(1,100)]:
                show('gap '+str(a)+'-'+str(b),[v for v in on if v['marked'] and a<=v['distance']<b and f(v)],W)
if __name__=='__main__':
    for code in sources:run(code)
    run(join=True)
