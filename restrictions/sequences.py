"""Does a change constrain the next change? Keep each observed pair, exchange the exits."""
from atlas import *
from itertools import combinations
from scipy.sparse import csr_matrix, hstack
from scipy.special import expit
from scipy.optimize import minimize
from collections import namedtuple
Batch=namedtuple('Batch','i j weight hand sheet')
def build(ws,control):
    t=sets(ws)[1];d=defaultdict(list)
    for k,i in zip(groupkey(ws,t,control),t):
        d[k].append(i)
    i=[];j=[];u=[]
    for v in d.values():
        for a,b in combinations(v,2):
            if ws[a].line!=ws[b].line:
                assert ws[a].hand==ws[b].hand and ws[a].text==ws[b].text
                i.append(a);j.append(b);u.append(1/(len(v)-1))
    sh=encode([w.sheet for w in ws])
    return Batch(np.array(i),np.array(j),np.array(u),np.array([ws[a].hand for a in i]),sh[i])
def mat(a,p):
    z=encode(a);n=max(z)+1
    col=np.stack([z[i-1]*n+z[j] for i,j in ((p.i,p.i),(p.j,p.j),(p.i,p.j),(p.j,p.i))],1)
    return csr_matrix((np.tile([1.,1.,-1.,-1.],len(p.i)),col.ravel(),np.arange(0,4*len(col)+1,4)),shape=(len(col),n*n))
def equal(a,p):
    z=encode(a)
    return sum(sign*(z[i-1]==z[j+1]) for sign,i,j in ((1,p.i,p.i),(1,p.j,p.j),(-1,p.i,p.j),(-1,p.j,p.i)))
def contrast(a,p):
    z=encode(a)
    return sum(sign*(z[i-1]==z[j+1])*(z[i-1]!=z[i]) for sign,i,j in ((1,p.i,p.i),(1,p.j,p.j),(-1,p.i,p.j),(-1,p.j,p.i)))
def learn(x,y):
    def fg(b):
        z=x@b
        return y@np.logaddexp(0,-z)+.5*b@b,b-x.T@(y*expit(-z))
    r=minimize(fg,np.zeros(x.shape[1]),jac=True,method='L-BFGS-B',options={'maxiter':500})
    if not r.success:raise ValueError(r.message)
    return r.x
def cv(p,x,label):
    scores=np.zeros(len(p.i))
    for h in '12345':
        mask=p.hand==h
        scores[mask]=x[mask]@learn(x[~mask],p.weight[~mask])
    for h in ['all',*'12345']:
        keep=np.ones(len(p.i),bool) if h=='all' else p.hand==h
        w=p.weight[keep];s=scores[keep];sh=p.sheet[keep]
        if not len(w):continue
        gain=1-np.logaddexp(0,-s)/math.log(2)
        t=np.unique(sh)
        g=np.bincount(sh,weights=gain*w)[t];v=np.bincount(sh,weights=w)[t]
        ix=np.random.default_rng(874).integers(len(t),size=(4999,len(t)))
        ci=np.quantile(g[ix].sum(1)/v[ix].sum(1),[.025,.975])
        use=abs(s)>1e-7;win=s>1e-7
        yield [label,h,len(t),len(w),round(w.sum(),2),round(w[use].sum(),2),
               round(w[win].sum()/w[use].sum(),5) if use.any() else '',round(w@gain/w.sum(),6),*ci.round(6)]
def compare(u,p):
    A=Counter();B=Counter()
    for i,j,w in zip(p.i,p.j,p.weight):
        A[u[i-1],u[i]]+=w; A[u[j-1],u[j]]+=w
        B[u[i-1],u[j]]+=w; B[u[j-1],u[i]]+=w
    return A,B
def run(cd,j,ctrl,out,counts):
    ws=stream(cd,j);p=build(ws,ctrl);pre=[cd,j,ctrl]
    print(*pre,'centres',len(set(p.i)|set(p.j)),'swaps',len(p.i),'mass',round(2*p.weight.sum(),1))
    for name,f in [('literal',str),('reduced',core)]:
        tok=[f(w.text) for w in ws]
        moves=[clipped(x,y) for x,y in zip(tok,tok[1:])]
        ids=[codeof(edit(x,y)) for x,y in zip(tok,tok[1:])]
        feats={}
        for k,typ in enumerate(['side','detail','action','length','delta','specific']):
            u=[m[k] for m in moves] if k<5 else ids
            A,B=compare(u,p)
            if k<5:feats[typ]=mat(u,p)
            if cd!='ZL' or j:continue
            keys=set(A)|set(B)
            if k==5:keys={t for t in keys if all(x[0] in 'LRI' for x in t)}
            zeros=sorted([t for t in keys if A[t]==0],key=lambda t:(-B[t],t))
            for a,b in sorted(keys):
                if k==5 and B[a,b]<.5 and A[a,b]<1:continue
                counts.writerow([*pre,name,typ,a,b,round(A[a,b],5),round(B[a,b],5)])
            if zeros:print(name,typ,'largest zero',zeros[0],round(B[zeros[0]],3))
            if not k:print('same then same',round(A['=','='],3),round(B['=','='],3))
        full=hstack(list(feats.values()),format='csr')
        heads=[units(x)[0] for x in tok];rest=[x[len(h):] for h,x in zip(heads,tok)]
        memory=csr_matrix(np.stack([equal(x,p) for x in (heads,rest,tok)]+[contrast(x,p) for x in (heads,rest,tok)],1))
        models=[('side',feats['side']),('all_edits',full),('outside_matches',memory),('both',hstack([full,memory],format='csr'))]
        if ctrl=='centrole' and cd=='ZL' and not j:
            models += [(label+'_'+str(r),x/np.sqrt(r)) for label,x in models[:2] for r in (10,100,1000)]
        for label,x in models:
            for row in cv(p,x,label):
                if row[1]=='all':print(name,*row)
                out.writerow([*pre,name,*row])
if __name__=='__main__':
    with (base/'sequences.csv').open('w',newline='') as f,(base/'crossed.csv').open('w',newline='') as g:
        wr,gr=csv.writer(f),csv.writer(g)
        wr.writerow('reading joined control form model test_hand sheets comparisons weight decisive correct_decisive avg_bits lo hi'.split())
        gr.writerow('reading joined control form type entering exiting actual_weight crossed_weight'.split())
        for cd,j in [('ZL',False),('IT',False),('RF',False),('ZL',True)]:
            for ctrl in (['centrole','middle'] if cd=='ZL' and not j else ['centrole']):run(cd,j,ctrl,wr,gr)
