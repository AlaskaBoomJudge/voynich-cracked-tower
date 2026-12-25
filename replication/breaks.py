"""Use ordinary within-line contacts learned on other sheets to test interruptions."""
from readers import *
@dataclass
class Edge:
    page:str
    locus:str
    hand:str
    pos:int
    n:int
    a:str
    b:str
    tag:str
    first:bool
    @property
    def half(self):return fold[self.page]
    @property
    def pair(self):return end(self.a),start(self.b)
    @property
    def line(self):return self.page,self.locus
def edges(code='ZL',join=False):
    raw=rawbody(code)
    for para in paragraphs(records(code)):
        a=''
        for r in para:
            ss=segments(raw[loc(r)],join);idx=0
            assert sum(ss,[])==r.words(not join),loc(r)
            n=sum(map(len,ss))
            for j,block in enumerate(ss):
                for k,b in enumerate(block):
                    tag='plain' if k else 'gap' if j else 'wrap'
                    if a and ok(a) and ok(b):
                        yield Edge(r.page,r.locus,r.hand,idx,n,a,b,tag,r.para_start)
                    a=b;idx+=1
def show_decisions(es,tag):
    c=defaultdict(Counter)
    for e in es:
        u,v=e.pair
        if u not in ('y','r','s','l','n') or e.a=='y':continue
        k='y' if u=='y' else 'rs' if u in 'rs' else 'ln'
        if e.b.startswith(('a','da')):c['d',k][int(v=='d')]+=1
        if e.b.startswith(('o','qo')):c['q',k][int(v=='q')]+=1
        if parse(e.b)[1] in HEADS:c['tall',k][int(parse(e.b)[1] in HEADS[:2])]+=1
    print(tag,'N',len(es))
    for x in ('d','q','tall'):
        print(' ',x,'Y RS LN',*['%s/%s'%(c[x,k][1],c[x,k].total()) for k in ('y','rs','ln')])
def matrices(es):
    # Regularized interaction. Compare observed conditional probabilities to the
    # unconditional right marginal. The same learned table scores every test category.
    names=sorted(set(a for e in es for a in e.pair));key={a:j for j,a in enumerate(names)}
    size=len(names);result=[]
    for half in (0,1):
        m=np.zeros((size,size))
        for e in es:
            if e.half!=half and e.tag=='plain':
                a,b=e.pair;m[key[a],key[b]]+=1
        prior=(m.sum(0)+1)/(m.sum()+size)
        w=np.log2((m+80*prior)/((m.sum(1)[:,None]+80)*prior))
        result.append(w)
    return key,np.array(result)
def measure(es,code='ZL',join=False,draws=999):
    key,W=matrices(es)
    pages={e.page for e in es if e.tag=='gap'}
    print(code,'joined',join,'edges',Counter(e.tag for e in es),'gap pages',len(pages))
    for tag in ('plain','gap','wrap'):
        subset=[e for e in es if e.page in pages and e.tag==tag]
        show_decisions(subset,tag)
    rng=np.random.default_rng(81)
    for mode in ('page','hand','offset'):
        buckets=defaultdict(lambda:defaultdict(list))
        if mode=='offset':
            lines=defaultdict(list)
            for e in es:lines[e.line].append(e)
            for lid,ee in lines.items():
                gaps=[e.pos for e in ee if e.tag=='gap']
                if not gaps:continue
                for e in ee:
                    if e.tag=='wrap':continue
                    gap=min(gaps,key=lambda x:abs(x-e.pos));dist=e.pos-gap
                    if abs(dist)<=2:buckets[dist][e.page].append(e)
        else:
            for e in es:
                if e.page in pages:buckets[e.tag][e.page if mode=='page' else (e.hand,e.half)].append(e)
        for tag in sorted(buckets):
            groups=buckets[tag]
            n=0;scores=np.zeros(draws+1);same=np.zeros(draws+1);loss=[]
            for k,g in groups.items():
                if len(g)<2:continue
                h=g[0].half;m=W[h];n+=len(g)
                a,b=np.array([(key[u],key[v]) for e in g for u,v in [e.pair]]).T
                ix=np.tile(b,(draws+1,1));rng.permuted(ix[1:],axis=1,out=ix[1:])
                z=m[a,ix].sum(1);scores+=z;same+=(a==ix).sum(1)
                loss.append((z[0]-z[1:].mean(),len(g)))
            x=np.array(loss)
            boot=np.random.default_rng(62).integers(0,len(x),(5000,len(x)))
            b=x[boot].sum(1);ci=np.quantile(b[:,0]/b[:,1],[.025,.975])
            print(mode,tag,n,'score excess %+.4f, CI %+.4f %+.4f, p>=%.4f, same %.0f vs %.1f'%((scores[0]-scores[1:].mean())/n,*ci,np.mean(scores>=scores[0]-1e-8),same[0],same[1:].mean()))
        if mode=='page' and code=='ZL' and not join:
            print('most common contacts and learned weights by test half')
            for (a,b),v in Counter(e.pair for e in es if e.tag=='plain').most_common(20):print(a,b,v,*W[:,key[a],key[b]].round(2))
if __name__=='__main__':
    for code in sources:
        measure(list(edges(code)),code)
    measure(list(edges('ZL',True)),'ZL',True)
