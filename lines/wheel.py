"""Can a ring of openings put the middle two lines back in order?"""
from base import *
from itertools import permutations, combinations
from math import log
labels='oyqdsBT.'
K=7
def code(x): return labels.index('B' if x in ('ch','sh') else 'T' if x in ('k','p','f','t') else x if x in labels else '.')
def seq(p):return [code(opening(r)) for r in p]
def counts(ps):
    seen=np.zeros((8,8)); expected=seen.copy()
    for p in ps:
        s=seq(p)
        v=np.bincount(s,minlength=8)
        expected+=(np.outer(v,v)-np.diag(v))/len(s)
        np.add.at(seen,(s[:-1],s[1:]),1)
    return seen,expected
def fit(ps,verbose=False):
    c,e=counts(ps)
    out={}
    # log lift vs within-paragraph shuffle; shrink toward 1 by pseudo-counts.
    def estimate(key,prior=3):
        key=np.array(key,dtype=int)
        obs=np.bincount(key.ravel(),weights=c.ravel())
        exp=np.bincount(key.ravel(),weights=e.ravel())
        return np.log((obs+prior)/(exp+prior))[key]
    i,j=np.indices((8,8))
    out['avoid']=estimate(i==j)
    out['each repeat']=estimate(np.where(i==j,i+1,0))
    # Small descriptive model, selected after looking at the pooled data.
    out['hints']=estimate(np.select([(i==j)&np.isin(i,[0,2,5]),(i==j)&np.isin(i,[1,3,6]),
                        np.isin(i,[0,3])&(j==2),(i==2)&(j==5), (i==1)&(j==2),(i==2)&(j==6)],
                        [1,2,3,4,5,6],0))
    out['table']=estimate(i*8+j,5)
    best={}
    for perm in permutations(range(1,K)):
        order=(0,)+perm
        pos=np.argsort(order)
        step=(pos[None,:]-pos[:,None])%K
        # Unknowns are neutral. A wheel may skip positions, but its step weights
        # cannot depend on the current symbol. Also test one favored step.
        for kind in ['wheel','one step','adaptive']:
            idx=step if kind=='wheel' else np.where(step==0,0,np.where(step==1,1,2))
            if kind=='adaptive':
                # Open slots have observed rate above their background.
                tmp=estimate(np.pad(step,((0,1),(0,1)),constant_values=K),5)[:K,:K]
                idx=np.where(step==0,0,np.where(tmp>0,1,2))
            key=np.pad(idx,((0,1),(0,1)),constant_values=K)
            w=estimate(key,5)
            w[-1,:]=w[:,-1]=0
            if kind=='one step' and w[0,order[1]]<=w[0,order[2]]:continue
            score=(c*w-e*(np.exp(w)-1)).sum()
            if kind not in best or score>best[kind][0]+1e-8:
                best[kind]=score,order,w
        # Exhaust all 15 pairs of nonzero offsets. Keep training and test separate.
        for holes in combinations(range(1,K),2):
            idx=np.where(step==0,0,np.where((step==holes[0])|(step==holes[1]),1,2))
            w=estimate(np.pad(idx,((0,1),(0,1)),constant_values=K),5)
            w[-1,:]=w[:,-1]=0
            if w[0,order[holes[0]]]<=np.median(w[0,:K]):continue
            score=(c*w-e*(np.exp(w)-1)).sum()
            if 'cutouts' not in best or score>best['cutouts'][0]+1e-8:
                best['cutouts']=score,order,w
    for name,(score,order,w) in best.items():
        out[name]=w
        if verbose:
            # Relabel so the most favored step is +1. The other step weights
            # are permuted with the labels, giving identical predictions.
            step=1 if name!='wheel' else 1+np.argmax(w[0,list(order)[1:]])
            order=[order[(k*step)%K] for k in range(K)]
            print(name,''.join(labels[k] for k in order),np.round(np.exp(w[0,list(order)]),2))
    if verbose:print('table',np.exp(out['table']).round(2))
    return out
def difference(s,w):
    a,b,c,d=s
    return w[a,b]+w[b,c]+w[c,d]-w[a,c]-w[c,b]-w[b,d]
def summarize(records, names):
    vals=np.array([r[1] for r in records])
    ids=[r[0] for r in records]
    distinct=sorted(set(ids))
    ix=[distinct.index(i) for i in ids]
    block=np.zeros((len(distinct),len(names)))
    credit=0.5+0.5*np.sign(np.round(vals,9))
    advantage=1-np.logaddexp(0,-vals)/np.log(2)
    np.add.at(block,ix,credit-.5)
    rng=np.random.default_rng(953)
    bs=rng.multinomial(len(distinct),[1/len(distinct)]*len(distinct),size=5000)
    intervals=.5+np.quantile((bs@block)/(bs@np.bincount(ix))[:,None],[.025,.975],axis=0)
    print('swaps',len(records),'sheets',len(distinct))
    for k,name in enumerate(names):
        print('%13s: %5.1f%%  [%4.1f, %4.1f]  bits %6.3f   wins/ties/losses'%(name,100*credit[:,k].mean(),*(100*intervals[:,k]),advantage[:,k].mean()),*(sum(credit[:,k]==i) for i in [1,.5,0]))
def run(ps=paras):
    records=[]
    for fold_id in [0,1]:
        rules=fit([p for p in ps if split(p)!=fold_id],True)
        v=[]
        for p in ps:
            if split(p)!=fold_id:continue
            s=seq(p)
            for i in range(len(s)-3):
                v.append((sheet(p),[difference(s[i:i+4],w) for w in rules.values()]))
        records+=v
        print(fold_id, np.mean(np.sign(np.round([r[1] for r in v],9)),axis=0)/2+.5)
        c,e=counts([p for p in ps if split(p)==fold_id])
        for name in ['one step','cutouts']:
            win=rules[name]==rules[name].max()
            print(name, 'hits',c[win].sum(),'of',c[:7,:7].sum(),'expected',e[win].sum())
    summarize(records,list(rules))
if __name__=='__main__':
    run()
