"""Uniformly rethread each uninterrupted stretch with its own directed transitions."""
from moves import *
from itertools import islice
def paths(s):
    links=defaultdict(Counter)
    for a,b in zip(s,s[1:]):links[a][b]+=1
    path=[s[0]]
    def visit(a):
        if len(path)==len(s):
            yield tuple(path);return
        for b,n in links[a].items():
            if n:
                links[a][b]-=1;path.append(b)
                yield from visit(b)
                path.pop();links[a][b]+=1
    yield from visit(s[0])
def summarize(rows):
    x=np.array(rows)
    y=(x[:,:-2]==x[:,2:])&(x[:,:-2]!=x[:,1:-1])
    return np.stack([y.sum(1),*[(x[:,:-d]==x[:,d:]).sum(1) for d in range(2,9)]],1)
def evalset(ws,feature,clamp=0,R=4999):
    rng=np.random.default_rng(53);obs=np.zeros(8);sim=np.zeros((R,8));pool=np.zeros(8)
    byhand=defaultdict(lambda:np.zeros(3));sizes=Counter()
    key={};cnt=0
    for s in groups(ws):
        x=tuple(key.setdefault(feature(w.text),len(key)) for w in s)
        # Control the same first two and last two if clamp = 1.
        if len(x)<3:continue
        if len(x)>17:sizes['long']+=1;continue
        rows=[x[:clamp]+p+(x[-clamp:] if clamp else ()) for p in paths(x[clamp:len(x)-clamp])]
        assert x in rows and len(set(rows))==len(rows)
        cnt=max(cnt,len(rows));sizes['used']+=1;sizes['can_move']+=len(rows)>1
        z=summarize(rows);a=z[rows.index(x)];m=z.mean(0)
        obs+=a;byhand[s[0].hand]+=np.array([a[0],m[0],z[:,0].var()])
        pool+=np.ptp(z,0)>0
        sim+=z[rng.integers(len(z),size=R)] if len(rows)>1 else a
    print('extra fixed edges',clamp,sizes,'max paths',cnt)
    for i,h in enumerate(['return_if_switched',*range(2,9)]):
        v=sim[:,i];print(h,int(obs[i]),round(float(v.mean()),2),np.percentile(v,[2.5,97.5]),'varying',int(pool[i]),'p+',round((1+sum(v>=obs[i]))/(R+1),4),'p-',round((1+sum(v<=obs[i]))/(R+1),4))
    print('hand: actual expected sd',[(h,round(a),round(float(b),2),round(math.sqrt(c),2)) for h,(a,b,c) in sorted(byhand.items())])
if __name__=='__main__':
    for code,j in [('ZL',False),('ZL',True),('IT',False),('RF',False)]:
        ws=stream(code,j)
        def head(w):return units(core(w))[0]
        print(code,j,'head');evalset(ws,head)
        if code=='ZL' and not j:
            evalset(ws,head,1)
            print('unstripped');evalset(ws,lambda w:units(w)[0])
            print('reduced final');evalset(ws,lambda w:units(core(w))[-1])
