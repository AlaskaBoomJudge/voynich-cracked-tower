"""Hide one marked drawing on each test line. Train conditional choice models on other sheets."""
from breaks import *
from scipy.optimize import minimize
from scipy.sparse import csr_matrix
def candidates(code='ZL',join=False,inside=False):
    rows=records(code);body=rawbody(code);lines=defaultdict(list)
    for e in edges(code,join):
        if e.tag!='wrap':lines[e.line].append(e)
    for p in paragraphs(rows):
        for r in p:
            g=lines[loc(r)]
            if body[loc(r)].count('<->')!=1:continue
            # Full clean lines only, no hidden errors or dropped slots.
            if len(g)<3 or len(g)!=g[0].n-1:continue
            if inside:g=g[1:-1]
            if len(g)<3 or sum(e.tag=='gap' for e in g)!=1:continue
            yield g
def design(g,k):
    a,b=g.pair
    if 'P' in k:
        yield 'pos',min(4,g.pos)
        yield 'back',min(4,g.n-g.pos)
        yield 'fraction',int(6*g.pos/g.n)
    if 'E' in k:yield 'end',a
    if 'S' in k:yield 'start',b
    if 'C' in k:yield 'contact',a,b
    if 'W' in k:
        yield 'left2',units(g.a)[-2:]
        yield 'right2',units(g.b)[:2]
        yield 'leftsize',min(len(units(g.a)),7)
        yield 'rightsize',min(len(units(g.b)),7)
        yield 'prefix',spelling(g.b)
        yield 'leftstart',start(g.a)
        yield 'rightend',end(g.b)
def fit(train,test,k):
    vocab={}
    def encode(gs,mode):
        row=[];col=[];target=[];idx=[]
        for j,g in enumerate(gs):
            for e in g:
                for key in design(e,k):
                    if mode:vocab.setdefault(key,len(vocab))
                    if key in vocab:row.append(len(target));col.append(vocab[key])
                idx.append(j);target.append(int(e.tag=='gap'))
        X=csr_matrix((np.ones(len(col)),(row,col)),shape=(len(target),len(vocab)))
        return X,np.array(target),np.array(idx)
    def prob(z,id):
        exp=np.exp(z)
        return exp/np.bincount(id,weights=exp)[id]
    trainx,y,ix=encode(train,True)
    def opt(w):
        p=prob(trainx@w,ix)
        return -y@np.log(p)+w@w,trainx.T@(p-y)+2*w
    fit=minimize(opt,np.zeros(len(vocab)),jac=True,method='L-BFGS-B',options={'maxiter':300,'ftol':1e-11})
    assert fit.success,fit.message
    X,z,j=encode(test,False);pr=prob(X@fit.x,j)
    return np.split(pr,np.flatnonzero(np.diff(j))+1)
def report(gs,name,wr=None):
    print(name,len(gs),'mean spaces %.2f'%np.mean(list(map(len,gs))))
    for k in ('none','P','E','S','ES','ESC','ESCW','PESCW'):
        results=[];stats=defaultdict(list)
        for a in (0,1):
            train=[g for g in gs if g[0].half!=a];test=[g for g in gs if g[0].half==a]
            predictions=fit(train,test,k) if k!='none' else [np.ones(len(g))/len(g) for g in test]
            for g,probs in zip(test,predictions):
                truth=next(i for i,e in enumerate(g) if e.tag=='gap')
                p=probs[truth];higher=sum(probs>p+1e-10);tie=sum(abs(probs-p)<1e-10)
                acc=(1/tie if not higher else 0.)
                results.append([acc,0. if higher>=2 else min(1,(2-higher)/tie),math.log2(len(g)*p)])
                stats[a].append(acc)
                if wr and k=='ESCW':
                    r=g[0];shown=' '.join([g[0].a]+[t.b for t in g])
                    wr.writerow([r.page,r.locus,a,shown,len(g),truth+1,' '.join(str(i+1) for i,t in enumerate(probs) if abs(t-max(probs))<1e-10),round(float(p),5),round(float(max(probs)),5),' '.join('%.5f'%v for v in probs)])
        print(' %-7s top1 %.3f top2 %.3f bits %.3f halves %.3f %.3f'%(k,*np.mean(results,0),np.mean(stats[0]),np.mean(stats[1])))
if __name__=='__main__':
    with (home/'hidden.csv').open('w',newline='') as f:
        wr=csv.writer(f);wr.writerow(['page','locus','test_half','line','choices','actual_after','predicted_after','p_actual','p_best','probabilities'])
        for c in sources:report(list(candidates(c)),c,wr if c=='ZL' else None)
    report(list(candidates(join=True)),'joined')
    report(list(candidates(inside=True)),'interior only')
