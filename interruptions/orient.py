"""Orient two separated fragments of one line without using their sizes or the picture."""
from scaling import *
from scipy.optimize import minimize
from scipy.sparse import csr_matrix
def cue(s):
    return int(spelling(s[0])=='bare' or s[0].startswith('qo'))-int(s[-1].endswith(('m','g')))
def sign(z):return int(z>1e-8)-int(z< -1e-8)
def part(s,mode):
    F,L=s[0],s[-1];x=[]
    if 'S' in mode:
        x+=[('initial',start(F)),('tall',spelling(F)),('first2',units(F)[:2])]
    if 'E' in mode:
        x+=[('terminal',end(L)),('last2',units(L)[-2:])]
    if 'L' in mode:x+=[('count',min(8,len(s))),('width',min(12,sum(len(w) for w in s)//3))]
    if 'I' in mode:
        for i,w in enumerate(s[1:-1]):
            if ok(w):x+=[('anyini',start(w)),('anyend',end(w))]
    return Counter(x)
def encode(g,mode):
    r,a,b,first,dist=g
    x=part(a,mode);x.subtract(part(b,mode))
    if 'P' in mode:
        x['pair',end(a[-1]),start(b[0])]+=1
        x['pair',end(b[-1]),start(a[0])]-=1
    return x
def fit(X):
    # Each training row is a signed difference. No constant. Reversing pieces negates the score.
    lookup={};idx=[];row=[];v=[]
    for i,ds in enumerate(X):
        for k,t in ds.items():
            if t:idx.append(lookup.setdefault(k,len(lookup)));row.append(i);v.append(t)
    A=csr_matrix((np.array(v,dtype=float),(row,idx)),shape=(len(X),len(lookup)))
    def target(w):
        h=A@w
        return np.sum(np.logaddexp(0,-h))+w@w,-A.T@(1/(1+np.exp(h)))+2*w
    fit=minimize(target,np.zeros(A.shape[1]),jac=True,method='L-BFGS-B',options={'ftol':1e-11})
    assert fit.success
    return Counter(dict(zip(lookup,fit.x)))
def test(x,w):return sum(w[k]*v for k,v in x.items())
def score(data,mode):
    if mode=='rule':return [cue(a)-cue(b) for r,a,b,_,_ in data]
    if mode=='longer':return [len(a)-len(b) for r,a,b,_,_ in data]
    features=[encode(g,mode) for g in data]
    model={h:fit([x for g,x in zip(data,features) if fold[g[0].page]!=h]) for h in [0,1]}
    return [test(x,model[fold[g[0].page]]) for x,g in zip(features,data)]
def samples(code='ZL',join=False):
    raw=rawbody(code);dist={(t['page'],t['locus']):t['distance'] for t in dataset(code,join) if t['marked']}
    for p in paragraphs(records(code)):
        for i,r in enumerate(p):
            ss=segments(raw[loc(r)],join)
            if len(ss)==2 and all(ss) and all(ok(s[j]) for s in ss for j in (0,-1)):
                yield (r,*ss,int(i==0),dist.get(loc(r),-1))
def stats(label,rows):
    groups=defaultdict(lambda:np.zeros(2));z=Counter()
    for r,v in rows:
        d=sign(v);z[d]+=1
        if d:groups[meta[r.page]['sheet']]+=[1,int(d==1)]
    print(' %-16s %3d %3d %3d  incl ties %.3f   decided'%(label,z[1],z[-1],z[0],(z[1]+z[0]/2)/max(1,z.total())),compare(groups))
def run(code='ZL',join=False):
    ds=list(samples(code,join));later=[g for g in ds if not g[3]]
    print(code,join,'win loss tie / ties half / decisions only with sheet 95%')
    stats('opening rule',[(r,cue(a)-cue(b)) for r,a,b,i,z in ds if i])
    preds={}
    for k in ['rule','longer','L','S','E','SE','SEP','SEPLI']:
        pred=score(later,k);preds[k]=pred
        stats(k,[(g[0],s) for g,s in zip(later,pred)])
    for key,func in [('two each',lambda g:min(len(g[1]),len(g[2]))>=2),('equal lengths',lambda g:len(g[1])==len(g[2])),
                     ('under 1',lambda g:0<=g[-1]<1),('1 or more',lambda g:g[-1]>=1),('half0',lambda g:fold[g[0].page]==0),('half1',lambda g:fold[g[0].page]==1)]:
        stats(key,[(g[0],s) for g,s in zip(later,preds['rule']) if func(g)])
    if code!='ZL' or join:return
    stats('SE on rule ties',[(g[0],s) for g,s,t in zip(later,preds['SE'],preds['rule']) if not t])
    print('raw first and last cues')
    for k,func in [('bare',lambda s:spelling(s[0])=='bare'),('qo',lambda s:s[0].startswith('qo')),('m/g',lambda s:s[-1].endswith(('m','g'))),('starts d/s/y + ch/sh',lambda s:flag(s[0],'right')==1)]:
        print(k,Counter((int(func(a)),int(func(b))) for r,a,b,_,_ in later))
    with (out/'orient.csv').open('w',newline='') as f:
        w=csv.writer(f);w.writerow(['page','locus','left','right','left_points','right_points','gap_estimate',*preds])
        for i,(r,a,b,_,z) in enumerate(later):
            w.writerow([*loc(r),' '.join(a),' '.join(b),cue(a),cue(b),round(z,5) if z>=0 else '',*[round(float(v[i]),7) for v in preds.values()]])
if __name__=='__main__':
    for code in sources:run(code)
    run(join=True)
