"""Which partition of the written form is useful for matching words to places?"""
from inventory import *
from functools import lru_cache
def components(ws):
    us=[units(core(w.text)) for w in ws]
    raw=[units(w.text) for w in ws]
    def col(rows):
        vs=[''.join(v) for v in rows];return np.where(np.array(vs)!='',encode(vs),-1)
    def split(seq,k):
        return col([x[:k] for x in seq]),col([x[k:] for x in seq])
    x=split(us,1);y=split(us,-1);u=split(us,2);v=split(us,-2)
    a=split(raw,1);b=split(raw,-1)
    return np.stack([col(us),*x,*y,*u,*v,*a,*b,col(raw),col([x[1:-1] for x in us])],axis=1)
models={'word':[0],'opening':[1],'remainder':[2],'first':[1,2],'last':[3,4],'first2':[5,6],'last2':[7,8],
        'literal_first':[9,10],'literal_last':[11,12],'literal_word':[13],
        'first_word':[1,2,0],'last_word':[3,4,0],'both_edges':[1,4],'interior':[1,14,4],'both_cuts':[1,2,3,4,0],
        'all_cuts':[0,1,2,3,4,5,6,7,8]}
def test(ws,control='edge',export=False):
    cells,edges,mat=data(ws)
    if control=='loose':
        # Position classes and pages unchanged. Sample up to four alternate partners per slot.
        d=defaultdict(list)
        for i,w in enumerate(ws):d[w.page,w.role].append(i)
        cells=list(d.values())
    x=components(ws)
    pairs=[];weights=[];rng=random.Random(342)
    for cell in cells:
        if len(cell)<2:continue
        if control=='loose' and len(cell)>9:
            for i in cell:
                for j in rng.sample([q for q in cell if q!=i],4):
                    if x[i,0]!=x[j,0]:pairs.append((i,j));weights.append(.125)
        else:
            for i,j in combinations(cell,2):
                if x[i,0]!=x[j,0]:pairs.append((i,j));weights.append(1/(len(cell)-1))
    a,b=np.array(pairs).T;weight=np.array(weights)
    features=np.zeros((len(pairs),x.shape[1],3),dtype=np.int8)
    for left,right in [(a,b),(b,a)]:
        for dx in [-5,-4,-3,-2,-1,1,2,3,4,5]:
            seg=np.array([w.segment for w in ws]);t=left+dx;valid=(t>=0)&(t<len(ws))&(t!=right)
            t=t.clip(0,len(ws)-1);valid&=seg[t]==seg[left]
            u=x[t]
            features[:,:,min(abs(dx),3)-1]+=((u==x[left]).astype(np.int8)-(u==x[right]))*((u!=-1)&valid[:,None])
    z=features.reshape(len(pairs),-1)
    if export:return a,b,weight,z
    f=np.array([w.half for w in ws])[a]
    sid=encode([ws[i].sheet for i in a]);n=sid.max()+1
    draws=np.random.default_rng(121).multinomial(n,[1/n]*n,size=4999)
    den=draws@np.bincount(sid,weights=weight)
    scores={}
    for name,k in models.items():
        feats=z[:,[3*j+d for j in k for d in range(3)]].astype(float);pred=np.zeros(len(a))
        for fold in (0,1):
            bb=estimate(feats[f!=fold],weight[f!=fold],list(range(len(k))))
            pred[f==fold]=feats[f==fold]@bb
        scores[name]=1-np.logaddexp(0,-pred)/math.log(2)
    for left,right in [('first','last'),('first','first2'),('first','last2'),('first','literal_first'),('first','word'),('both_cuts','first'),('all_cuts','both_cuts')]:
        scores[left+'-'+right]=scores[left]-scores[right]
    print(control,len(a),'pairs')
    for name,q in scores.items():
        v=q*weight*1000
        ci=np.percentile((draws@np.bincount(sid,weights=v))/den,[2.5,97.5])
        print('%-22s %7.2f [%7.2f,%7.2f]'%(name,v.sum()/weight.sum(),*ci))
if __name__=='__main__':
    for c,j in [('ZL',False),('IT',False),('RF',False),('ZL',True)]:
        print(c,j,flush=True);test(corpus(c,j))
        if c=='ZL' and not j:test(corpus(c,j),'loose')
