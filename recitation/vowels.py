"""Would a Latin-like sequence of five nuclei be detectable in five terminal categories?"""
from test_order import *
letters='aeiou'
def counts(x,e):
    return np.bincount(5*x[e]+x[e+1],minlength=25).reshape(5,5)
def weights(m):
    m=m+1.
    return np.log2(m*m.sum()/np.outer(m.sum(1),m.sum(0)))
def vowel_stream(book):
    return np.array([letters.index(t[1]) for t in streams(source(book))['coarse']],int)
def table(source):
    return weights(counts(source,np.arange(len(source)-1)))
perms=np.array(list(itertools.permutations(range(5))))
def variants(w):return w[perms[:,:,None],perms[:,None,:]].reshape(120,25)
def extract(gs,mode='core'):
    ts=flat(gs);n,e,g=index_layout(gs)
    f=core if mode=='core' else str
    return np.array([{'y':2,'l':1,'r':3,'n':0}.get(f(t)[-1],4) for t in ts]),e,g
def centered(x,e,g):
    # Expected directed pair counts under independent uniform permutations inside fragments.
    c=np.bincount(g*5+x,minlength=(1+max(g))*5).reshape(-1,5)
    lengths=c.sum(1)
    exp=c.T@(c/lengths[:,None])-np.diag((c/lengths[:,None]).sum(0))
    assert abs(exp.sum()-len(e))<1e-6
    return (counts(x,e)-exp).ravel()/len(e)
def run(R=999):
    latin={b:vowel_stream(b) for b in ('Caesar','Pliny')};rng=np.random.default_rng(394)
    records0=[]
    print('A match gives excess Latin transition score vs exact within-fragment shuffles, in bits per join.')
    for h in '123':
        templates=[get_layout(h),*[get_layout(h,c,j) for c,j in [('ZL',True),('IT',False),('RF',False)]]]
        blocks=[extract([s for r,g,f in rows(h,half=q) for s in g]) for q in (0,1)]
        for book,other in [('Caesar','Pliny'),('Pliny','Caesar')]:
            model=variants(table(latin[book]))
            source=latin[other]
            for test in ['core','literal','joined','IT','RF','positive']:
                gs=templates[{'joined':1,'IT':2,'RF':3}.get(test,0)]
                x,e,g=extract(gs,'literal' if test=='literal' else 'core')
                if test=='positive':x=source[:len(x)]
                d=centered(x,e,g)
                out=model@d
                # Search all permutations for every shuffle, with group counts held exactly.
                shuffle=[]
                for _ in range(R if test=='core' else 199):
                    shuffled=x[np.argsort(g+rng.random(len(x)))]
                    shuffle.append((counts(shuffled,e)-counts(x,e)).ravel()/len(e)+d)
                null=(np.array(shuffle)@model.T).max(1)
                p=(1+sum(null>=max(out)-1e-12))/(1+len(null))
                fit=''.join(letters[j] for j in perms[out.argmax()])
                print(h,book,test,'fixed %.5f best %.5f best-map %s shuffled95 %.5f search-p %.4f'%(out[0],max(out),fit,np.quantile(null,.95),p))
                records0.append([h,book,test,len(e),out[0],max(out),fit,np.quantile(null,.95),p])
            for test in ['core','positive']:
                scores=[];start=0
                for x,e,g in blocks:
                    if test=='positive':x=source[start:start+len(x)]
                    start+=len(x);scores.append(model@centered(x,e,g))
                z=[scores[i][scores[1-i].argmax()] for i in [0,1]]
                print('   apply opposite sheet mapping',test,np.round(z,5),'average',round(np.mean(z),5))
    with (base/'vowels.csv').open('w',newline='') as f:
        wr=csv.writer(f);wr.writerow('hand Latin sample joins fixed best permutation null95 p'.split());wr.writerows(records0)
if __name__=='__main__':run()
