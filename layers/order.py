"""Keep test windows fixed. Predict which two of the middle lines were swapped."""
from peel import *
from wheel import summarize
def features(w):
    for policy in policies:
        z=strip(w,policy)
        yield units(z)[0] if z else '_'
    for policy in ('q','bench','four'):
        v=strip(w,policy)
        yield w[:len(w)-len(v)] or '-'
    yield units(w)[-1]
def run(merge):
    names=policies+['q flag','bench flag','four flags','last of first']
    out=[]; short=[]; clear=[]
    for f in (0,1):
        train=[p for p in ps if split(p)!=f]
        test=[p for p in ps if split(p)==f]
        signs=lambda r:list(features(token(r,0,merge)))
        tables=[]
        for k in range(len(names)):
            obs=Counter();exp=Counter()
            for p in train:
                s=[signs(r)[k] if token(r,0,merge) else '?' for r in p]
                obs.update(zip(s,s[1:]))
                for i,x in enumerate(s):
                    for j,y in enumerate(s):
                        if i!=j:exp[x,y]+=1/len(s)
            tables.append(defaultdict(float,{ab:np.log((obs[ab]+5)/(n+5)) for ab,n in exp.items()}))
        for p in test:
            for i in range(len(p)-3):
                q=p[i:i+4]
                if not all(token(r,0,merge) for r in q):continue
                res=[difference(s,t) for s,t in zip(zip(*(signs(r) for r in q)),tables)]
                out.append((sheet(p),res))
                if all(len(units(token(r,0,merge)))>1 for r in q):short.append((sheet(p),res))
                if all(not token(r,0,merge).startswith('q') for r in q):clear.append((sheet(p),res))
    for title,rows in [('all',out),('no one-unit words',short),('no q starts',clear)]:
        print(title,'fused',merge)
        summarize(rows,names)
if __name__=='__main__':
    run(False);run(True)
