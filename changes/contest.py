"""Which of two left words gets which of two matched right words?"""
from moves import *
from functools import cache
def flip(e):return Move(e.side,e.i,e.new,e.old)
def edges(x):
    u=units(x);return u[0],u[-1]
def matches(ws,fn,mode):
    g=defaultdict(list)
    for i,w in enumerate(ws):
        if w.before!='plain':continue
        key=(w.page,w.role,*edges(w.text))
        if mode=='tight':key+=(*edges(fn(w.text)),len(units(fn(w.text))))
        if mode=='local':key+=(w.segment,)
        g[key].append(i)
    xs=[fn(w.text) for w in ws]
    return [(i,j) for s in g.values() for i,j in combinations(s,2)
        if (j-i>=3 if mode=='local' else ws[i].line!=ws[j].line) and xs[i-1]!=xs[j-1] and xs[i]!=xs[j]]
def library(ws,fn):
    lib=defaultdict(Counter)
    for a,b in zip(ws,ws[1:]):
        if b.before!='plain' or a.hand not in '123':continue
        x,y=fn(a.text),fn(b.text);e=edit(x,y)
        for h in set('123')-{a.hand}:
            lib[h][e]+=1;lib[h][x,y]+=1
    @cache
    def score(h,x,y):
        e=edit(x,y)
        if e.side not in 'LRI':return np.array([x==y,0,0,0,0,0,0],float)
        f=lib[h][e]-lib[h][x,y];b=lib[h][flip(e)]-lib[h][y,x]
        assert f>=0 and b>=0
        carried=len(units(x))-len(e.old)
        return np.array([0,small(e),carried,f>0,math.log1p(f),math.log1p(b),math.log1p(f)-math.log1p(b)],float)
    return score
def analyze(ws,fn,score,mode,verbose,rng):
    pairs=matches(ws,fn,mode)
    sheets=encode([ws[i].sheet for i,j in pairs]);n=max(sheets)+1
    X=[fn(w.text) for w in ws]
    def margin(i,j):
        a,b,c,d=X[i-1],X[i],X[j-1],X[j];h=ws[i].hand
        assert h==ws[j].hand
        return score(h,a,b)+score(h,c,d)-score(h,a,d)-score(h,c,b)
    z=np.stack([margin(i,j) for i,j in pairs]);pred=np.sign(np.round(z,8))
    hand=np.array([int(ws[i].hand) for i,j in pairs]);page=np.array([ws[i].page for i,j in pairs])
    same=np.array([len({X[i-1],X[i],X[j-1],X[j]})==4 for i,j in pairs])
    print('literal' if fn==str else 'reduced',mode,'choices',len(pairs),'unique joins',len(set(t for v in pairs for t in v)),n,'sheets')
    w=rng.multinomial(n,np.full(n,1/n),size=3000)
    fields=['same','single','carried','seen','forward','backwards','direction']
    def show(mask,k,title):
        val=pred[mask,k]
        t=sheets[mask];eligible=val!=0
        if not len(val) or not eligible.sum():return
        u=np.bincount(t,weights=val,minlength=n);v=np.bincount(t,weights=eligible,minlength=n)
        ci=np.percentile(50+50*(w@u)/np.maximum(1,w@v),[2.5,97.5])
        by=[]
        for h in [1,2,3]:
            j=val[hand[mask]==h]
            by.append(round(50+50*float(j.sum())/max(np.count_nonzero(j),1),1))
        print('%-20s %6d %6d %6d   %.2f   %.2f [%.2f,%.2f]'%(title,len(val),(val>0).sum(),eligible.sum(),50+50*val.mean(),50+50*val[eligible].mean(),*ci),by)
    for k,title in enumerate(fields):
        if verbose or k in (1,4,6):show(hand>0,k,title)
    # Tests on the subset with no exact equality possible, and no simple copying advantage.
    tied=same&(pred[:,1]==0)&(pred[:,2]==0)
    for k in (4,6):
        if verbose:show(same,k,'distinct_'+fields[k])
        show(tied,k,'tied_'+fields[k])
    if verbose and fn==core and mode=='tight':
        with (out/'choices.csv').open('w',newline='') as f:
            wr=csv.writer(f);wr.writerow(['hand','right1','right2','a','b','c','d','four_distinct',*fields])
            for k,(i,j) in enumerate(pairs):
                wr.writerow([hand[k],ws[i].where(),ws[j].where(),X[i-1],X[i],X[j-1],X[j],int(same[k]),*pred[k].astype(int)])
if __name__=='__main__':
    rng=np.random.default_rng(811)
    for c,j in [('ZL',False),('IT',False),('RF',False),('ZL',True)]:
        print(c,j)
        full=c=='ZL' and not j
        ws=[w for w in stream(c,j) if w.hand in '123']
        sets=[set(w.sheet for w in ws if w.hand==h) for h in '123']
        assert all(not a&b for a,b in combinations(sets,2))
        for fn in ([str,core] if full else [core]):
            score=library(ws,fn)
            for mode in ('page','tight','local'):analyze(ws,fn,score,mode,full,rng)
