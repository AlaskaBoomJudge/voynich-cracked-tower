"""A two-state model of which reduced opening gets chosen, tested on other physical sheets."""
from moves import *
from scipy.optimize import minimize
from scipy.special import softmax
classes=['k','t','ch','sh','a','o','l','other']
K=len(classes)
def dataset(ws,roster):
    def head(w):
        a=units(core(w.text))[0]
        return classes.index(a) if a in classes else K-1
    y=np.array([head(w) for w in ws]);n=len(y)
    roles='open line resume second inside stop end'.split()
    finals='y n r l o m s'.split()
    X=np.zeros((n,1+len(roles)+K+len(finals)+1+len(roster)+K+3))
    lengths=Counter(w.line for w in ws)
    for i,w in enumerate(ws):
        X[i,0]=1;X[i,1+roles.index(w.role)]=1
        L=lengths[w.line];X[i,-3:]=[(w.j-1)/max(1,L-1),min(2,L/10),min(w.j,4)/4]
        q=1+len(roles)
        if w.before!='plain':continue
        prev=ws[i-1];X[i,q+y[i-1]]=1;q+=K
        e=end(prev.text);X[i,q+(finals.index(e) if e in finals else len(finals))]=1;q+=len(finals)+1
        if prev.text in roster:X[i,q+roster.index(prev.text)]=1
        q+=len(roster)
        if prev.before=='plain':X[i,q+y[i-2]]=1
    seg=encode([w.segment for w in ws]);starts=np.r_[0,1+np.flatnonzero(np.diff(seg))]
    time=np.arange(n)-starts[seg];steps=[np.flatnonzero(time==t) for t in range(time.max()+1)]
    return X,y,steps
def train(data,rho,seed=24):
    X,y,steps=data;n,p=X.shape;row=np.arange(n);eye=np.eye(K)[y]
    # Fixed linear preconditioner. Keep the ridge penalty in the original coordinates.
    P=np.linalg.inv(np.linalg.cholesky(X.T@X/K+4*np.eye(p))).T
    scale=1/math.sqrt(n/K)
    def natural(x):return np.r_[(P@x[:p*K].reshape(p,K)).ravel(),scale*x[p*K:]]
    def f(x):
        v=natural(x)
        a=v[:p*K].reshape(p,K);b=v[p*K:];eta=X@a
        if rho==0:
            probs=softmax(eta,axis=1);loss=-np.log(probs[row,y]).sum()
            grad=(X.T@(probs-eye)).ravel()
        else:
            up=softmax(eta+b,axis=1);dn=softmax(eta-b,axis=1)
            u=up[row,y];d=dn[row,y];alpha=np.zeros(n);mass=np.zeros(n)
            for t,ix in enumerate(steps):
                prior=.5 if not t else .5+rho*(alpha[ix-1]-.5)
                hits=prior*u[ix];mass[ix]=hits+(1-prior)*d[ix];alpha[ix]=hits/mass[ix]
            loss=-np.log(mass).sum()
            # Smoothed state weights from backward likelihoods scaled by forward normalizers.
            a1=np.ones(n);a0=np.ones(n)
            for ix in steps[:0:-1]:
                m=u[ix]*a1[ix]/mass[ix];q=d[ix]*a0[ix]/mass[ix]
                a1[ix-1]=(m+q+rho*(m-q))/2;a0[ix-1]=(m+q-rho*(m-q))/2
            gamma=alpha*a1
            assert np.allclose(gamma+(1-alpha)*a0,1)
            gu=gamma[:,None]*(up-eye);gd=(1-gamma)[:,None]*(dn-eye)
            grad=np.r_[(X.T@(gu+gd)).ravel(),(gu-gd).sum(0)]
        g=grad+4*v
        return loss+2*np.dot(v,v),np.r_[(P.T@g[:p*K].reshape(p,K)).ravel(),scale*g[p*K:]]
    init=np.zeros(p*K) if rho==0 else np.r_[np.zeros(p*K),np.random.default_rng(seed).normal(0,.23,K)/scale]
    r=minimize(f,init,jac=True,method='L-BFGS-B',options={'ftol':1e-9,'maxiter':800})
    assert r.success,r.message
    v=natural(r.x)
    return r.fun,v[:p*K].reshape(p,K),v[p*K:]
def evaluate(model,ws,data,rho,keep=''):
    _,a,b=model;X,y,_=data;eta=X@a;row=np.arange(len(y))
    if not rho:return np.log2(softmax(eta,axis=1)[row,y])
    up=softmax(eta+b,axis=1)[row,y];dn=softmax(eta-b,axis=1)[row,y]
    z=.5;val=np.zeros(len(ws))
    for i,w in enumerate(ws):
        prior=.5+rho*(z-.5) if w.before=='plain' or w.before==keep else .5
        val[i]=up[i]*prior+dn[i]*(1-prior);z=up[i]*prior/val[i]
    return np.log2(val)
def study(ws,save=False):
    results=[];fits=[]
    for h in '123':
        for k in [0,1]:
            tr,te=([w for w in ws if w.half==u and w.hand==h] for u in [1-k,k])
            roster=[w for w,n in Counter(w.text for w in tr).most_common(32)]
            train_data=dataset(tr,roster);test_data=dataset(te,roster)
            scores=[]
            for rho in (0,-.8,.5,.9,1.):
                model=min((train(train_data,rho,seed) for seed in ([24,337] if rho else [24])),key=lambda q:q[0])
                scores.append(evaluate(model,te,test_data,rho))
                if rho:
                    b=model[2];b=b if b[0]>=0 else -b
                    fits.append([h,k,rho,*np.round(b,5)])
                if rho==1:
                    for keep in ('gap','wrap'):scores.append(evaluate(model,te,test_data,rho,keep))
            for w,x in zip(te,np.array(scores).T):
                results.append((w,x))
    sheet=encode([w.sheet for w,x in results]);n=sheet.max()+1
    rng=np.random.default_rng(384);wt=rng.multinomial(n,np.full(n,1/n),size=4999)
    h=np.array([int(w.hand) for w,x in results]);z=np.stack([x for w,x in results])
    def show(title,v):
        num=np.bincount(sheet,weights=v);den=np.bincount(sheet)
        ci=1000*np.percentile((wt@num)/(wt@den),[2.5,97.5])
        print('%18s %.3f [%.3f,%.3f] '%(title,1000*v.mean(),*ci),[round(float(1000*v[h==a].mean()),3) for a in (1,2,3)])
    print('n',len(h),'baseline bits',round(float(-z[:,0].mean()),5))
    for i,label in enumerate(['alternating','short','slow','constant'],1):show(label,z[:,i]-z[:,0])
    show('carry_gap_delta',z[:,5]-z[:,4]);show('carry_wrap_delta',z[:,6]-z[:,4])
    if save:
        with (out/'state_weights.csv').open('w',newline='') as f:
            wr=csv.writer(f);wr.writerow(['hand','test_half','rho',*classes]);wr.writerows(fits)
        with (out/'states.csv').open('w',newline='') as f:
            wr=csv.writer(f);wr.writerow('start hand half baseline alternating short slow constant carry_gap carry_wrap'.split())
            for w,x in results:wr.writerow([w.where(),w.hand,w.half,*np.round(x,7)])
if __name__=='__main__':
    for c,j in [('ZL',False),('IT',False),('RF',False),('ZL',True)]:
        print(c,j,flush=True);study(stream(c,j),c=='ZL' and not j)
