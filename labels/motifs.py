"""Dissect the panel-level similarity of label and paragraph fragments."""
from matches import *
def feature(w,m):
    u=units(w)
    return {'all':grams(w),'start':grams(w)[:1],'end':grams(w)[-1:],'middle':grams(w)[1:-1],'one':list(u),
            'first':[u[0]],'last':[u[-1]],'two':list(zip(u,u[1:])),
            'long':[u[i:i+4] for i in range(len(u)-3)],'noae':[g for g in grams(w) if 'a' not in g and not any(k.startswith('e') for k in g)]}[m]
def detail(g,mode='all',filtering='raw'):
    s=0;null=np.zeros(49999);rng=np.random.default_rng(99);diffs=[];parts=Counter()
    for page in g:
        lab=[[w for r in l if filtering not in ('f','c') or r.subkind==filtering for w in clean([r])] for l,c in page]
        text=[list(clean(c)) for _,c in page]
        if filtering=='unique':
            known={norm(w) for b in text for w in b}
            lab=[[w for w in a if norm(w) not in known] for a in lab]
        if filtering=='norm':
            lab=[list(map(norm,a)) for a in lab];text=[list(map(norm,b)) for b in text]
        if filtering=='distinct':
            lab=[sorted(set(a)) for a in lab];text=[sorted(set(b)) for b in text]
        if filtering=='joined':
            lab=[list(clean(l,'joined')) for l,c in page];text=[list(clean(c,'joined')) for _,c in page]
        if filtering=='noshared':
            lab=[[w for w in a if w not in {v for b in text for v in b}] for a in lab]
        F=[Counter(x for w in a for x in feature(w,mode)) for a in lab+text]
        keys=sorted(set().union(*F));n=len(page)
        z=np.array([[b[k] for k in keys] for b in F],dtype=float)
        z/=np.maximum(np.linalg.norm(z,axis=1,keepdims=True),1)
        M=z[:n]@z[n:].T; delta=M.diagonal()-M.mean(1)
        s+=np.trace(M)
        parts.update(dict(zip(keys,((z[:n]-z[:n].mean(0))*z[n:]).sum(0))))
        perm=rng.random((len(null),n)).argsort(1)
        null+=M[np.arange(n),perm].sum(1)
        diffs.extend(delta)
        if mode=='all' and filtering=='raw':
            print('contributions',[(ll[0].page,round(float(d),3),int((row>row[i]+1e-8).sum()+1)) for i,((ll,_),d,row) in enumerate(zip(page,delta,M))])
    print('%-7s %-9s'%(mode,filtering),'obs %5.3f null %5.3f excess %5.3f'%(s,null.mean(),s-null.mean()),'positive',sum(d>1e-10 for d in diffs),'of',len(diffs),'p>=%.5f'%((1+sum(null>=s-1e-8))/50000))
    if mode in ('all','middle','end') and filtering=='raw':print('contributing',*[(''.join(k),round(float(v),3)) for k,v in parts.most_common(12)])
    assert np.isclose(sum(diffs),sum(parts.values()))
if __name__=='__main__':
    g=pages('P',True)
    for m in ('all','middle','start','end','one','first','last','two','long','noae'):detail(g,m)
    for f in ('norm','f','c','joined','distinct','noshared','unique'):detail(g,'all',f)
    for h in g:detail([h])
    print('stricter groups, same folio')
    import re
    sg=defaultdict(list)
    for h in g:
        for a,b in h:sg[re.match(r'f\d+',a[0].page)[0]].append((a,b))
    print(list(map(len,sg.values())))
    detail([x for x in sg.values() if len(x)>1]);detail([x for x in sg.values() if len(x)>1],'all','unique')
