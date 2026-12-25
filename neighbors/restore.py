"""Keep a reversible spelling record. Predict each stripped choice from the skeletons alone."""
from sides import *
from scipy.special import logsumexp
@lru_cache(None)
def separate(w):
    b=norm(w);p=w[:cut(w)] or '-'
    ell=b[-1] if b.endswith(('r','l')) else ''
    if ell:b=b[:-1]+'L'
    h='';g=''
    if b.startswith(('ch','sh')):h=b[:2];b='B'+b[2:]
    if b.startswith(('k','t')):g=b[0];b='K'+b[1:]
    return b,p,ell,h,g
def put(b,p,ell,h,g):
    if b.startswith('K'):b=g+b[1:]
    if b.startswith('B'):b=h+b[1:]
    if b.endswith('L'):b=b[:-1]+ell
    return (p if p!='-' else '')+b
def coarse(w,n):
    if n==0:return w
    if n==1:return norm(w)
    b,p,ell,h,g=separate(w)
    return put(b,'-','L','B' if n>=3 else h,'K' if n>=4 else g)
def slots(b):
    if b[0]=='a':yield 'd',1
    if b[0]=='o':yield 'q',1
    if b[0] in ('K','p','f'):yield 'tall',1
    if b[-1]=='L':yield 'lr',2
    if b[0]=='B':yield 'bench',3
    if b[0]=='K':yield 'kt',4
@dataclass
class Item:
    r:object
    i:int
    n:int
    a:str
    w:str
    z:str
    segment:str
    @property
    def half(self):return fold[self.r.page]
    @property
    def sheet(self):return meta[self.r.page]['sheet']
    @property
    def base(self):return separate(self.w)[0]
def items(code='ZL',join=False):
    body=rawbody(code);ls=[]
    for p in paragraphs(records(code)):
        for r in p:
            ss=segments(body[loc(r)],join);off=0
            assert sum(ss,[])==r.words(not join)
            for j,s in enumerate(ss):
                for i,w in enumerate(s):
                    if not ok(w):continue
                    a=s[i-1] if i and ok(s[i-1]) else ''
                    z=s[i+1] if i+1<len(s) and ok(s[i+1]) else ''
                    ls.append(Item(r,i+off,len(r.words(not join)),a,w,z,'gap' if j and not i else 'wrap' if not i else 'body'))
                off+=len(s)
    return ls
def feats(x,v):
    b=x.base;u=units(b)
    yield 'constant',1
    yield 'hand',x.r.hand
    yield 'section',x.r.section
    yield 'hand_section',x.r.hand,x.r.section
    yield 'base',b
    yield 'size',min(8,len(u))
    yield 'start',u[:1]
    yield 'first2',u[:2]
    yield 'end',u[-1:]
    yield 'last2',u[-2:]
    yield 'bh',b,x.r.hand
    if v=='local':return
    yield 'col',min(x.i,7)
    yield 'fraction',int(x.i*6/x.n)
    yield 'remaining',min(x.n-x.i,3)
    yield 'edge',x.segment
    yield 'handedge',x.segment,x.r.hand
    yield 'paragraph',x.r.para_start,x.segment
    if v=='position':return
    for tag,w in (('prev',x.a),('next',x.z)):
        if v=='past' and tag=='next':continue
        if not w:
            yield tag,'boundary'
            continue
        t=w if v=='shown' or (v=='pen' and tag=='prev') else separate(w)[0]
        yield tag,'head',start(t)
        yield tag,'end',end(t)
        yield tag,'headhand',start(t),x.r.hand
        yield tag,'endhand',end(t),x.r.hand
        yield tag,'pair',start(t),end(t)
        yield tag,'body',t
def predict(xs,y,mode):
    vocab={};a=[];b=[]
    for j,x in enumerate(xs):
        for f in feats(x,mode):a.append(j);b.append(vocab.setdefault(f,len(vocab)))
    X=csr_matrix((np.ones(len(a)),(a,b)),shape=(len(xs),len(vocab)))
    half=np.array([x.half for x in xs]);labels=np.array(sorted(set(y)))
    out=np.zeros((len(xs),len(labels)))
    for h in (0,1):
        z=X[half!=h];Y=(np.array(y)[half!=h,None]==labels).astype(float)
        def obj(flat):
            w=flat.reshape(z.shape[1],-1);score=z@w;lp=score-logsumexp(score,axis=1)[:,None]
            return -(lp*Y).sum()+4*flat@flat,(z.T@(np.exp(lp)-Y)).ravel()+8*flat
        fit=minimize(obj,np.zeros(z.shape[1]*len(labels)),jac=True,method='L-BFGS-B',options={'maxiter':300,'ftol':1e-9})
        assert fit.success
        score=X[half==h]@fit.x.reshape(z.shape[1],-1)
        out[half==h]=np.exp(score-logsumexp(score,axis=1)[:,None])
    good=labels[out.argmax(1)]
    bits=-np.log2(out[np.array(y)[:,None]==labels])
    return good,bits
def experiment(code='ZL',join=False,full=False):
    xs=items(code,join);task=defaultdict(list);c=Counter()
    print(code,join,len(xs),'N types once 10+ cumulative 10/50/100/200/500 n50 n75 n90 perplexity')
    for n in range(5):
        c=Counter(coarse(x.w,n) for x in xs)
        print(n,*measures(c))
    for i,x in enumerate(xs):
        b,p,l,h,g=separate(x.w)
        assert put(b,p,l,h,g)==x.w
        mask=[mode for mode,k in slots(b)]
        assert sum(m in ('d','q','tall') for m in mask)<=1
        if p!='-':assert set(mask)&{'d','q','tall'}
        for mode,k in slots(b):task[mode].append((i,k,separate(x.w)[k]))
    adjustable=np.array([bool(list(slots(x.base))) for x in xs])
    print('with any choice',adjustable.sum())
    if full:
        with (root/'families.csv').open('w',newline='') as f:
            wr=csv.writer(f);wr.writerow(['rank','skeleton','total','cum_pct','spellings','forms'])
            seen=defaultdict(Counter);cum=0
            for x in xs:seen[x.base][x.w]+=1
            for rank,(b,n) in enumerate(c.most_common(),1):
                cum+=n;wr.writerow([rank,b,n,round(100*cum/len(xs),4),len(seen[b]),' '.join('%s(%d)'%q for q in seen[b].most_common())])
    for variant in (('local','position','past','both','pen','shown') if full else ('both',)):
        print(variant,'accuracy then bits per choice, simple majority')
        work=[[x.base,'-','','',''] for x in xs];loss=np.zeros(len(xs))
        for mode,pool in sorted(task.items()):
            sub=[xs[i] for i,k,val in pool];Y=[val for i,k,val in pool]
            forecast,bits=predict(sub,Y,variant)
            print(' ',mode,len(sub),'%.4f %.5f %.4f'%(np.mean(forecast==np.array(Y)),bits.mean(),max(Counter(Y).values())/len(Y)))
            for (i,k,v),t,L in zip(pool,forecast,bits):work[i][k]=str(t);loss[i]+=L
        words0=[put(*ls) for ls in work]
        correct=np.array([w==x.w for x,w in zip(xs,words0)])
        print('exact words, eligible exact, bits per word',int(correct.sum()),int(correct[adjustable].sum()),'%.4f %.4f %.4f'%(correct.mean(),correct[adjustable].mean(),loss.mean()))
        if variant=='both' and full:
            with (root/'spellings.csv').open('w',newline='') as f:
                w=csv.writer(f);w.writerow(['page','locus','position','half','source','skeleton','prefix','end','bench','tall','has_choice','predicted','correct','bits'])
                for x,elig,v,z,L in zip(xs,adjustable,words0,correct,loss):w.writerow([*loc(x.r),x.i+1,x.half,x.w,*separate(x.w),int(elig),v,int(z),round(L,5)])
if __name__=='__main__':
    experiment(full=True)
    experiment(join=True)
    for c in ('IT','RF'):experiment(c)
