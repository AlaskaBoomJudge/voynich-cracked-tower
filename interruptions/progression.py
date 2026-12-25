"""Test two position rules learned from uninterrupted lines, conditional on each pair's choices."""
from scaling import *
from scipy.optimize import minimize
from scipy.special import expit
def feats(i,n):
    return np.array([i==0,i==1,i==n-1,i==n-2,(i+.5)/n],float)
def decisions(w):
    if not ok(w):return
    for k in ('bench','left','right','q','tall'):
        v=flag(w,k)
        if v>=0:yield k,v
    if spelling(w) in ('o','y'):yield 'Y-tall',int(spelling(w)=='y')
    if w.startswith(('a','da')):yield 'd',int(w[0]=='d')
    if w.startswith(('ch','sh')):yield 'unprefixed-ch',int(w.startswith('ch'))
    yield 'any-y',int(w.endswith('y'))
    yield 'short',int(len(units(w))<=2)
    yield 'm-g',int(w.endswith(('m','g')))
def pairs(code='ZL',join=False):
    raw=rawbody(code)
    for p in paragraphs(records(code)):
        for r in p:
            if r.para_start:continue
            g=segments(raw[loc(r)],join)
            if len(g)>2 or not all(g):continue
            n=sum(map(len,g))
            if n<4:continue
            V=defaultdict(list);offset=0
            for b,s in enumerate(g):
                for i,w in enumerate(s):
                    X=feats(i+offset,n);Z=feats(i,len(s))
                    for k,value in decisions(w):V[k].append((value,b,X,Z))
                offset+=len(s)
            for k,vs in V.items():
                for (a,j,U,V1),(b,t,X,Z) in itertools.combinations(vs,2):
                    if a==b:continue
                    yield k,fold[r.page],r,('ordinary' if len(g)==1 else 'cross' if j!=t else 'same'),b,X-U,Z-V1
def train(rows):
    A=np.array([r[3] for r in rows]);Y=np.array([r[2] for r in rows])
    def target(w):
        h=A@w
        return np.sum(np.logaddexp(0,h)-Y*h)+w@w,A.T@(expit(h)-Y)+2*w
    fit=minimize(target,np.zeros(A.shape[1]),jac=True,method='L-BFGS-B',options={'ftol':1e-11})
    assert fit.success
    return fit.x
def metric(y,z):
    return np.logaddexp(0,(1-2*y)*z)/math.log(2)
def show(k,ts,full):
    d=defaultdict(lambda:np.zeros(2))
    a=np.array([v[1:] for v in ts]);ll=[]
    for r,y,x,z in ts:
        diff=metric(y,z)-metric(y,x);d[meta[r.page]['sheet']]+=[1,diff];ll.append([metric(y,x),metric(y,z)])
    if not ts:return
    w=(a[:,1]*a[:,2]<0)
    c=a[w]
    print('%14s'%k,len(a),'P(right=1) %.3f'%a[:,0].mean(),'loss whole/part %.3f %.3f'%tuple(np.mean(ll,0)),'gain',compare(d),'disagree whole wins %d/%d'%(sum(c[:,0]==(c[:,1]>0)),len(c)))
def run(code='ZL',join=False):
    print(code,join,'non-initial paragraph rows, different decisions in pairs, across one break')
    tab=defaultdict(list)
    for k,h,r,label,y,x,z in pairs(code,join):tab[k].append((h,r,y,x,z,label))
    for k,gs in sorted(tab.items()):
        scores=defaultdict(list);slopes=[]
        for h in (0,1):
            beta=train([g for g in gs if g[0]!=h and g[5]=='ordinary'])
            slopes.append(beta)
            for a,r,y,x,z,label in gs:
                if h==a and label!='ordinary':scores[label].append((r,y,x@beta,z@beta))
        show(k,scores['cross'],True)
        if code=='ZL' and not join:
            print('  avg logit first second last penultimate progress',np.round(np.mean(slopes,0),3))
            show('same side',scores['same'],False)
if __name__=='__main__':
    for code in sources:run(code)
    run(join=True)
