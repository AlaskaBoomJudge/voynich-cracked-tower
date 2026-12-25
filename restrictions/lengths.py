"""Does prior length predict q after controlling spelling and role?"""
from atlas import *
from scipy.special import expit
from scipy.optimize import minimize
from scipy.sparse import csr_matrix,hstack
def profile(w):
    e=sets(w)[0]
    for h in '12345':
        for i in e:
            a=w[i];b=w[i+1]
            if a.hand!=h or a.text[-1] not in 'slr':continue
            yield (a,b)
def width(x):return len(units(x))
def comparison(pairs,k,control,which):
    d=defaultdict(list)
    for a,b in pairs:
        y=b.text;x=a.text
        if which=='o' and not y.startswith(('o','qo')):continue
        if k==2 and width(x)==1:continue
        if k==3 and width(x)<3:continue
        g={'page':(a.page,b.role,x[-1]),'position':(a.page,b.j,x[-1]),'roles':(a.page,a.role,b.role,x[-1]),
           'word':(a.hand,x[-1],y.removeprefix('q')),'page_word':(a.page,x[-1],y.removeprefix('q')),
           'suffix':(a.page,b.role,units(x)[-k:]),'suffix_word':(a.hand,units(x)[-k:],y.removeprefix('q'))}[control]
        d[g].append((width(x)==k,y.startswith('q')))
    n=m=inform=actual=ex=var=0.
    for v in d.values():
        total=len(v);l=sum(x for x,y in v);q=sum(y for x,y in v)
        n+=l;m+=sum(x and y for x,y in v)
        if 0<l<total and 0<q<total:
            inform+=l;actual+=sum(x and y for x,y in v);ex+=l*q/total
            var+=l*q*(total-l)*(total-q)/(total**2*(total-1))
    return [int(n),int(m),int(inform),int(actual),round(ex,3),round(var**.5,3)]
def matrix(features):
    mats=[]
    for f in features:
        q=encode(f)
        mats.append(csr_matrix((np.ones(len(q)),(np.arange(len(q)),q))))
    return hstack(mats,format='csr')
def fit(x,y):
    def fg(b):
        z=x@b
        return np.logaddexp(0,z).sum()-y@z+.5*b@b,b+x.T@(expit(z)-y)
    r=minimize(fg,np.zeros(x.shape[1]),jac=True,method='L-BFGS-B',options={'maxiter':500})
    if not r.success:raise ValueError(r.message)
    return r.x
def predict(pairs,which,minimum):
    p=[(a,b) for a,b in pairs if width(a.text)>=minimum and (which=='all' or b.text.startswith(('o','qo')))]
    hand=np.array([a.hand for a,b in p]);sh=encode([a.sheet for a,b in p])
    truth=np.array([int(b.text.startswith('q')) for a,b in p])
    end=[a.text[-1] for a,b in p];n=[min(4,width(a.text)) for a,b in p]
    base_features=[end,[b.role for a,b in p],[a.role for a,b in p],[(e,b.role) for e,(a,b) in zip(end,p)]]
    if which=='o':base_features.extend([[units(b.text.removeprefix('q'))[1:2] for a,b in p],[b.text.removeprefix('q') for a,b in p]])
    codes=[matrix(base_features),matrix([*base_features,n])]
    prob=np.zeros((len(p),2))
    for h in '12345':
        keep=hand==h
        for j,X in enumerate(codes):prob[keep,j]=expit(X[keep]@fit(X[~keep],truth[~keep]))
    scores=np.log2(np.where(truth[:,None],prob,1-prob))
    gain=scores[:,1]-scores[:,0]
    for h in ['all',*'12345']:
        keep=hand==h if h!='all' else np.ones(len(hand),bool)
        v=np.bincount(sh[keep],weights=gain[keep])[np.unique(sh[keep])]
        ix=np.random.default_rng(584).integers(len(v),size=(4999,len(v)))
        yield [which,minimum,h,keep.sum(),truth[keep].sum(),*prob[keep].sum(axis=0).round(2),round(v.sum(),3),*np.percentile(v[ix].sum(1),[2.5,97.5]).round(3)]
def run():
    with (base/'lengths.csv').open('w',newline='') as f,(base/'length_validation.csv').open('w',newline='') as v:
        wr=csv.writer(f);vr=csv.writer(v)
        wr.writerow('reading joined choice width condition total hits informative informative_hits expected sd'.split())
        vr.writerow('reading joined choice min_width test_hand joins hits base_predictions extended_predictions gain_bits lo hi'.split())
        for c,j in [('ZL',False),('ZL',True),('IT',False),('RF',False)]:
            p=list(profile(stream(c,j)))
            for m in ['all','o']:
                for k in (1,2,3):
                    for ctrl in ['page','roles','position','suffix',*(['word','page_word','suffix_word'] if m=='o' else [])]:
                        s=comparison(p,k,ctrl,m)
                        wr.writerow([c,j,m,k,ctrl,*s])
                        if c=='ZL' and not j:print(m,k,ctrl,*s)
                    for row in predict(p,m,k):
                        vr.writerow([c,j,*row])
                        if row[2]=='all':print(c,j,'test',*row)
if __name__=='__main__':run()
