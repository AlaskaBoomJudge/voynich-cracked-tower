"""Conditional test for memory longer than one transition.

Given the first symbol and the directed edge counts in a paragraph, any
time-homogeneous first-order chain assigns all feasible paths equal probability.
Randomly order each vertex's exits and reject paths that get stuck early.
Labels on duplicate edges contribute a constant multiplicity. This samples
uniformly without fitting the chain and preserves each paragraph's endpoints.
"""
from wheel import *
from random import Random

def trails(s,draws,rng):
    adj=defaultdict(list)
    for x,y in zip(s,s[1:]):adj[x].append(y)
    mix=[v for v in adj.values() if len(set(v))>1]
    if not mix:return np.tile(s,(draws+1,1))
    out=[s]
    n=len(s)
    while len(out)<=draws:
        for v in mix:rng.shuffle(v)
        idx=[0]*8
        t=[s[0]]
        for i in range(n-1):
            x=t[-1]
            if idx[x]>=len(adj[x]):break
            t.append(adj[x][idx[x]])
            idx[x]+=1
        if len(t)==n:out.append(t)
    return np.asarray(out)
def diagnostics(draws=4999):
    sums=defaultdict(lambda:np.zeros(draws+1))
    rng=Random(671)
    mobile=windows=0
    for p in paras:
        s=seq(p); n=len(s)
        y=trails(s,draws,rng)
        if np.any(y[1:]!=y[0]):
            mobile+=1;windows+=n
        for lag in range(2,min(n,11)):
            repeat=y[:,:-lag]==y[:,lag:]
            sums['repeat '+str(lag)]+=repeat.sum(axis=1)
            sums['same pair '+str(lag)]+=(repeat[:,1:]&repeat[:,:-1]).sum(axis=1)
        for motif in ['dqB','oqB','ydq','ydqB','qBqB','oqoq','qoqo','dqBq','qBq','BqB','oqo','qdq']:
            if len(motif)>n:continue
            matches=np.ones((len(y),n+1-len(motif)),bool)
            for j,ch in enumerate(motif):matches&=y[:,j:j+matches.shape[1]]==labels.index(ch)
            sums[motif]+=matches.sum(axis=1)
    print(mobile,'paragraphs with alternative paths, containing',windows,'eligible lines')
    z=[]
    for k,x in sums.items():
        if np.std(x[1:])<1e-9:continue
        delta=(x-np.mean(x[1:]))/np.std(x[1:])
        z.append(delta)
        print('%15s: %4d vs %5.1f  z=%5.2f  p=%.4f'%(k,x[0],x[1:].mean(),delta[0],np.mean(abs(delta)>=abs(delta[0]))))
    extreme=np.max(np.abs(z),axis=0)
    print('max-statistic tail fraction over all diagnostics',np.mean(extreme>=extreme[0]))
if __name__=='__main__':diagnostics()
