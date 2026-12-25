"""Does the width pattern extend to ordinary spaces? Conditioning on both words separately."""
from distance import *
from scipy.sparse import csr_matrix
from scipy.sparse.linalg import lsmr
def pixels():
    rows=json.loads((out.parent/'results'/'ink'/'aligned.json').read_text())
    pool=defaultdict(list)
    for r in rows:
        pool[r['folio']].extend(w['x1']-w['x0'] for w in r['words'])
    ref={(r.page,r.locus):r for p in paragraphs(records('ZL')) for r in p}
    raw=rawbody('ZL')
    key,W=matrices(list(edges('ZL',True)))
    xs=[]
    for r in rows:
        p=r['folio'];l=r['locus'];f=ref[p,l];scale=np.median(pool[p])
        if '<->' in raw[p,l]:continue
        for a,b in zip(r['words'],r['words'][1:]):
            if b['index']!=a['index']+1 or max(a['fit'],b['fit'])>.25:continue
            A,B=a['text'],b['text']
            if not (ok(A) and ok(B)):continue
            assert f.words(False)[a['index']:b['index']+1]==[A,B]
            xs.append(dict(page=p,locus=l,pos=b['index'],n=r['n_text_words'],half=fold[p],a=A,b=B,
                u=key[end(A)],v=key[start(B)],distance=(b['x0']-a['x1'])/scale))
    return xs,W
def remove(xs,W,features):
    # Regress BOTH spacing and held-out contact score on additive categorical effects.
    # Conditional slope answers whether conventional joins have smaller gaps.
    idx={};cols=[];row=[]
    for i,t in enumerate(xs):
        for k in features:
            val=t[k] if k in t else (t['page'],t['locus']) if k=='line' else (min(4,t['pos']),min(4,t['n']-t['pos']))
            cols.append(idx.setdefault((k,val),len(idx)));row.append(i)
    X=csr_matrix((np.ones(len(cols)),(row,cols)),shape=(len(xs),len(idx)))
    gap=np.array([t['distance'] for t in xs]);score=np.array([W[t['half'],t['u'],t['v']] for t in xs])
    def resid(z):
        sol=lsmr(X,z,atol=1e-10,btol=1e-10,maxiter=3500)
        assert sol[1] in (1,2),sol[1]
        return z-X@sol[0]
    y=resid(gap);x=resid(score)
    g=defaultdict(lambda:np.zeros(2))
    for t,a,b in zip(xs,x,y):g[meta[t['page']]['sheet']]+=[a*a,a*b]
    r2=1-(x@x)/np.sum((score-score.mean())**2)
    # Sheet cluster sandwich, descriptive, treating the estimated score map as fixed.
    M=np.array(list(g.values()));n,d=np.sum(M,0);s=d/n;er=(M[:,1]-s*M[:,0])/n
    se=np.sqrt(np.sum(er**2)*len(g)/(len(g)-1))
    print(' '.join(features),'N',len(xs),'sheets',len(g),'score removed %.3f slope %.5f [%.5f,%.5f] residual correlation %.3f'%(r2,s,s-1.96*se,s+1.96*se,np.corrcoef(x,y)[0,1]))
def run(code='ZL',join=False):
    print(code,join)
    if code=='image':
        ds,W=pixels()
    else:
        data,W=entries(code,join)
        ds=[v for v in data if not v['marked']]
    print('unmarked only incl overlaps')
    for a,b in [(-10,.1),(.1,.2),(.2,.3),(.3,10)]:
        x=[t for t in ds if a<=t['distance']<b]
        print(a,b,len(x),compare(coeff(x,W)))
    if code=='ZL' and not join:
        print('by ordinary width for selected previous ends. Prefix present / eligible')
        for a,b in [(-10,.1),(.1,.2),(.2,.3),(.3,10)]:
            for kind in ('q','d'):
                counts=Counter()
                for t in ds:
                    if not a<=t['distance']<b:continue
                    u,v=t['a'],t['b']
                    if u=='y' or end(u) not in ('r','s','y','l','n'):continue
                    if kind=='q' and v.startswith(('o','qo')) or kind=='d' and v.startswith(('a','da')):
                        counts['rs' if end(u) in ('r','s') else 'y' if end(u)=='y' else 'ln',v[0]==kind]+=1
                print(kind,a,b,'rs y ln',*['%s/%s'%(counts[j,1],counts[j,0]+counts[j,1]) for j in ('rs','y','ln')])
    if code=='image':
        q=np.quantile([t['distance'] for t in ds],[0,.25,.5,.75,1])
        print('scan quartile edges',q)
        for a,b in zip(q,q[1:]):
            vs=[t for t in ds if a<=t['distance']<b or b==q[-1] and t['distance']==b]
            print('quartile',len(vs),compare(coeff(vs,W)))
    sub=[t for t in ds if 0<=t['distance']<.5]
    for feat in [('page',),('line','position','u','v'),('line','position','a','b')]:
        remove(sub,W,feat)
    if code=='ZL' and not join:
        counts=Counter(t[w] for t in sub for w in ('a','b'))
        remove([t for t in sub if min(counts[t['a']],counts[t['b']])>=10],W,('line','position','a','b'))
        for half in (0,1):remove([t for t in sub if t['half']==half],W,('line','position','a','b'))
if __name__=='__main__':
    for code in ['image','ZL','RF','IT']:run(code)
    run(join=True)
