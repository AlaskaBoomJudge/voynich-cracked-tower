"""Check whether matched deletions alone can concentrate a lexicon."""
from lexicon import *
def run(xs,reps):
    a,b=byhalf(xs,0)
    wt=a+b
    # Every occurrence of a spelling gets the same edit, including across test folds.
    options={}
    for w in wt:
        t=units(w);n=cut(w)
        if n:options[w]=[''.join(t[:i]+t[i+n:]) for i in range(len(t)-n+1)]
        assert not n or options[w][0]==norm(w)
    def score(m):
        x,y=Counter(),Counter()
        for w in wt:
            key=m.get(w,w)
            x[key]+=a[w];y[key]+=b[w]
        c=x+y
        shared=sum(c[k] for k in c if x[k] and y[k])
        other_top=sum(sum(other[k] for k,n in ref.most_common(75)) for ref,other in ((x,y),(y,x)))
        return np.array([len(c),sum(t==1 for t in c.values()),np.searchsorted(np.cumsum(sorted(c.values(),reverse=True)),len(xs)/2)+1,100*shared/len(xs),100*other_top/len(xs)])
    print('types, singletons, n50, shared%, held-out top75%')
    for name,j in [('raw',None),('prefix',0),('suffix',-1)]:
        print(name,score({w:t[j] for w,t in options.items()} if j!=None else {}).round(3))
    rng=random.Random(920)
    for name,without in [('anywhere',False),('avoid first when possible',True)]:
        scores=[score({w:rng.choice(t[1:] if without and len(t)>1 else t) for w,t in options.items()}) for r in range(reps)]
        print(name,'5/50/95',np.round(np.percentile(scores,[5,50,95],axis=0),3))
    print('novel exact spellings, rescued, rescued via bare on opposite half, new spelling recovered by family with >=2 known variants')
    for train,test in ((a,b),(b,a)):
        keys=Counter()
        for w in train:keys[norm(w)]+=1
        novel=[w for w in test if not train[w]]
        rescued=[w for w in novel if keys[norm(w)]]
        print(*(sum(test[w] for w in z) for z in (novel,rescued,[w for w in rescued if train[norm(w)]],[w for w in rescued if keys[norm(w)]>=2])))
    print('repeated support guard, group only when 2+ variants seen on both halves')
    sets=[Counter(norm(w) for w in g) for g in (a,b)]
    def guarded(w):return norm(w) if min(x[norm(w)] for x in sets)>=2 else w
    print(score({w:guarded(w) for w in wt}).round(3))
    print('bare guard, group only when bare occurs on each half')
    print(score({w:norm(w) for w in wt if a[norm(w)] and b[norm(w)]}).round(3))
if __name__=='__main__':
    run(sample(),200)
    print('joined');run(sample(True),50)
