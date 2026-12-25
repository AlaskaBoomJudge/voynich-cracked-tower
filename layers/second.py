"""Test an observation in EMS's Bench-initial line position (2021)."""
from peel import *
def bench(w):
    return int(w.startswith(('ch','sh')))
def features(r,w):
    g=r.hand or '?'
    return [('*',), (g,), (g,w[-1]), (g,w[-2:]), (g,w[-2:],'ch' in w or 'sh' in w,any(t in w for t in 'ktpf')), (g,w)]
def run(merge=False):
    print('merge',merge)
    for f in (0,1):
        hist=defaultdict(Counter)
        for r in corpus.primary_lines():
            if fold[r.page]==f:continue
            t=words(r,merge)
            for w,v in zip(t[1:-1],t[2:-1]):
                if ok(w) and ok(v):
                    for k in features(r,w):hist[k][bench(v)]+=1
        def pred(r,w):
            p=.5;probs=[]
            for i,k in enumerate(features(r,w)):
                alpha=[2,15,15,20,20,10][i]
                c=hist.get(k,Counter())
                p=(c[1]+alpha*p)/(c.total()+alpha)
                probs.append(p)
            return probs
        results=defaultdict(list)
        for p in ps:
            if split(p)!=f:continue
            for r in p:
                t=words(r,merge)
                if len(t)<6 or not all(map(ok,t[:5])):continue
                for k in (1,2,3,4):
                    w,v=t[k-1:k+1]
                    for g in ['all',r.hand]:
                        results[g,k].append([bench(v),*pred(r,w),pred(r,strip(w,'four'))[-1]])
                results['pos',1].append([bench(t[0]),bench(strip(t[0],'bench')),bench(t[1]),bench(t[2]),bench(t[3]),bench(t[4])])
        print('fold',f,'same lines >=6 clean first five, first/bare first/second/third/fourth/fifth',len(results['pos',1]),np.round(np.mean(results['pos',1],axis=0),3))
        for g in ['all','1','2','3']:
            print('hand',g,'obs, pred global, hand, final, last two, shape, previous word, after stripping')
            for i in range(1,5):
                print(i+1,len(results[g,i]),np.mean(results[g,i],axis=0).round(3))
if __name__=='__main__':
    run();run(True)
