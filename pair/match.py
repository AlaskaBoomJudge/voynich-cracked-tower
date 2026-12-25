"""Can one tell which of two same-paragraph continuations belongs to which opening?"""
from common import *
from itertools import combinations
from functools import lru_cache

@lru_cache(None)
def feats(w):
    s=strip(w,'four')
    u=units(w)
    a=[start(w),end(w),shape(w),str(min(6,len(u))),w,s,start(s),
       ''.join(u[-2:]),''.join(u[:2]),str(int(B(w)))]
    f={str(i)+':'+z:1. for i,z in enumerate(a)}
    for c in set(u):f['u:'+c]=.72
    return f

def matrix(rows):
    index={}
    for r in rows:
        for k in r:index.setdefault(k,len(index))
    x=np.zeros((len(rows),len(index)),dtype=np.float32)
    for j,r in enumerate(rows):
        for k,a in r.items():x[j,index[k]]=a
    return x

def avg(ws):
    x=Counter()
    t=[w for w in ws if ok(w)]
    for w in t:x.update(feats(w))
    return {k:v/len(t) for k,v in x.items()}

def compare(xs,save=False):
    # Same paragraph comparisons. Every participating line gets equal total weight.
    groups=defaultdict(list)
    for i,v in enumerate(xs):groups[v.pid].append(i)
    pairs=[(i,j,1/(len(g)-1)) for g in groups.values() for i,j in combinations(g,2)]
    a,b,w=map(np.array,zip(*pairs))
    halves=np.array([v.half for v in xs])
    sidx={s:i for i,s in enumerate(sorted({v.sheet for v in xs}))}
    sh=np.array([sidx[v.sheet] for v in xs])[a]
    counts=np.bincount(sh,weights=w,minlength=len(sidx))
    draws=np.random.default_rng(431).multinomial(len(sidx),np.ones(len(sidx))/len(sidx),5000)
    def interval(r):
        by=np.bincount(sh,weights=w*r,minlength=len(sidx))
        return (np.percentile((draws@by)/(draws@counts),[2.5,97.5])*100).round(1)
    def rate(r):return round(100*np.average(r,weights=w),2)
    print('lines, comparisons, lines participating, sheets',len(xs),len(a),round(w.sum()*2),len(sidx))
    # Each block is a dot product of styles of one word or average styles.
    # X1 * X2 is the dot product for all pairwise feature interactions.
    res={}
    for half in (0,1):
        tr=np.where(halves!=half)[0];te=np.where(halves==half)[0]
        lookup=np.zeros(len(xs),int);lookup[te]=np.arange(len(te))
        ix=np.where(halves[a]==half)[0];aa=lookup[a[ix]];bb=lookup[b[ix]]
        groups2=defaultdict(list)
        for i,z in enumerate(tr):groups2[xs[z].pid].append(i)
        def kernel(style):
            f=matrix([style(v) for v in xs])
            return f[te]@f[tr].T
        ks=[kernel(lambda v:feats(v.t[k])) for k in range(5)]
        tail=kernel(lambda v:avg(v.t[3:-1]))
        final=kernel(lambda v:feats(v.t[-1]) if ok(v.t[-1]) else {})
        length=kernel(lambda v:{'size':len(v.t)-10})
        def center(k):
            x=np.zeros_like(k)
            for g in groups2.values():
                if len(g)>1:
                    x[:,g]=(k[:,g]-k[:,g].mean(1,keepdims=True))*(len(g)/(len(g)-1))**.5
            return x
        def score(k,l):
            # Fitted bilinear compatibility is the pooled within-paragraph
            # cross-covariance on the training sheets. No fitting on test pairs.
            m=center(k)@center(l).T
            d=m[aa,aa]+m[bb,bb]-m[aa,bb]-m[bb,aa]
            return .5+.5*np.sign(np.where(abs(d)<.001,0,d))
        def assign(name,k,l):
            res.setdefault(name,np.zeros(len(a)))[ix]=score(k,l)
        for i in range(3):
            k,h=ks[i:i+2]
            for label,y in [(str(i+3),ks[i+2])]+([('4',ks[3]),('5',ks[4]),('4+avg',tail),('final',final),('length',length)] if i==0 else []):
                prefix=str(i+1)+str(i+2)+'>'+label
                for m,x in [('first',k),('second',h),('sum',k+h),('joint',k*h)]:
                    assign(prefix+'.'+m,x,y)
    print('input positions > target. % correct, sheet bootstrap interval, half 0 and 1')
    for name,r in res.items():
        print(name.ljust(15),rate(r),interval(r),*(round(100*np.average(r[halves[a]==h],weights=w[halves[a]==h]),1) for h in (0,1)))
        if name.endswith('.joint'):
            for kind in ['sum','joint']:
                d=res[name[:-5]+kind]-res[name[:-5]+'second']
                print('   '+kind+' minus second',rate(d),interval(d))
    if save:
        with (folder/'swaps.csv').open('w',newline='',encoding='utf8') as f:
            wr=csv.writer(f);wr.writerow(['paragraph','locus_A','locus_B','weight','fold',*res])
            for i,(p,q,u) in enumerate(pairs):wr.writerow([xs[p].pid,xs[p].r.locus,xs[q].r.locus,round(u,5),xs[p].half,*[r[i] for r in res.values()]])
if __name__=='__main__':
    compare(rows(),True)
    print('Merging uncertain spaces')
    compare(rows(merge=True))
