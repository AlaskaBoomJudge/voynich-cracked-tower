"""k/t choice models with page, paragraph, line spread, drift and self-copying. Offsets = what the rest of the word and the section ask for."""
from base import *
from scipy.optimize import minimize
from scipy.special import expit,log_expit
def letters(P,which="kt"):
    """list of pages: dict name, y, line idx, par idx, feats"""
    o=[]
    for p,d in P.items():
        y=[];ln=[];F=[]; 
        for i,l in enumerate(d["L"]):
            for j,w in enumerate(l):
                if which=="kt":
                    for q,c in enumerate(w):
                        if c in "kKtT": y.append(c in "kK"); ln.append(i); F.append((c in "KT",w[q-1] if q else "^",(w[q+1:]+"$")[:2],q==0 and j==0))
                else:
                    e=ed(w)
                    if sum(e): y.append(e[0]); ln.append(i); F.append((w[0],"q" in w,"C" in w or "S" in w,j==0 and i==0))
        m=d["meta"]; o.append(dict(p=p,n=len(d["L"]),y=np.array(y,bool),ln=np.array(ln,int),st=np.array(d["st"]),F=F,g=(m.get("L"),m.get("I"),m.get("H"))))
    return o
def offsets(D,skip=(),ridge=2.,frames=True):
    """ridge logistic; page group always, word frame if asked; the skipped pages are not used for learning"""
    V={}; rows=[]
    for d in D:
        r=[]
        for f in d["F"]:
            a=[("g",d["g"])]
            if frames: a+=[("b",f[0]),("p",f[1]),("n",f[2]),("n1",str(f[2])[:1]),("l",f[3])]
            r.append([V.setdefault(x,len(V)) for x in a])
        rows.append(np.array(r,int).reshape(len(r),6 if frames else 1))
    tr=[i for i,d in enumerate(D) if d["p"] not in skip and len(d["y"])]
    A=np.concatenate([rows[i] for i in tr]); y=np.concatenate([D[i]["y"] for i in tr]).astype(float)
    def f(b):
        e=b[A].sum(1); r=expit(e)-y; g=np.bincount(A.ravel(),np.repeat(r,A.shape[1]),len(V)); return -(np.where(y>0,log_expit(e),log_expit(-e))).sum()+ridge/2*(b@b),g+ridge*b
    b=minimize(f,np.zeros(len(V)),jac=True,method="L-BFGS-B").x
    for d,r in zip(D,rows): d["o"]=b[r].sum(1) if len(r) else np.zeros(0)
GR=np.linspace(-4,4,51); MQ=np.linspace(-2.4,2.4,7)
def norm(x,s): w=np.exp(-.5*(x/max(s,1e-3))**2); return w
def loglik(th,D,skip=()):
    """th: mu, sd page, sd line state, rho inside paragraph, rho at paragraph start, copy last, copy running(h=12)"""
    mu,sp,su,r1,r2,b1,b2=th; tot=0; wm=norm(MQ,1.); wm/=wm.sum(); M=MQ*sp
    dx=GR[1]-GR[0]
    def T(r):
        s=su*math.sqrt(max(1-r*r,1e-6)); s=max(s,dx*.6); K=norm(GR[None,:]-r*GR[:,None],s); return K/K.sum(1,keepdims=True)
    T1,T2=T(r1),T(r2); p0=norm(GR,max(su,dx*.6)); p0/=p0.sum()
    for d in D:
        if d["p"] in skip or not len(d["y"]): continue
        y=d["y"]; s=np.where(y,1.,-1.); e=d["o"]+mu+b1*d["c1"]+b2*d["c2"]
        X=(M[:,None,None]+GR[None,:,None]+e[None,None,:])*s
        lp=log_expit(X); L=np.zeros((len(M),len(GR),d["n"])); np.add.at(L.transpose(2,0,1),d["ln"],lp.transpose(2,0,1))
        a=np.tile(p0,(len(M),1)); lg=np.zeros(len(M))
        for i in range(d["n"]):
            if i: a=a@(T2 if d["st"][i] else T1)
            l=L[:,:,i]; k=l.max(1); a=a*np.exp(l-k[:,None]); z=a.sum(1); a/=z[:,None]; lg+=k+np.log(z)
        k=lg.max(); tot+=k+math.log((wm*np.exp(lg-k)).sum())
    return tot
def history(D,h=12):
    q=.5**(1/h)
    for d in D:
        s=np.where(d["y"],1.,-1.); d["c1"]=np.concatenate([[0],s[:-1]]) if len(s) else s; r=0; c=[]
        for v in s: c.append(r); r=r*q+(1-q)*v
        d["c2"]=np.array(c)
# which numbers are free, transform
KIND={"flat":"m","page":"mp","page+line":"mpu","page+paragraph+line":"mpu2","page+drift":"mpu1","drift+paragraph":"mpu12","copy last":"mb","copy running":"mbc","page+copy running":"mpbc","all":"mpu12bc"}
def unpack(x,kind):
    k=KIND[kind]; th=[0,0.,0.,0.,0.,0.,0.]; i=0
    for c in k:
        v=x[i]; i+=1
        if c=="m": th[0]=v
        elif c=="p": th[1]=abs(v)
        elif c=="u": th[2]=abs(v)
        elif c=="1": th[3]=expit(v); th[4]=th[3]
        elif c=="2": 
            th[4]=expit(v)*th[3] if "1" in k else 0.
            if "1" not in k: th[3]=expit(v)
        elif c=="b": th[5]=v
        elif c=="c": th[6]=v
    return th
def fit(D,kind,skip=()):
    x0={"m":0.,"p":.5,"u":.5,"1":2.,"2":1.,"b":.1,"c":.5}; x=[x0[c] for c in KIND[kind]]
    f=lambda x:-loglik(unpack(x,kind),D,skip)
    r=minimize(f,x,method="Nelder-Mead",options=dict(xatol=.02,fatol=.05,maxiter=70*len(x))); return unpack(r.x,kind),-r.fun
def simulate(th,d,S,rng,h=12):
    """S copies of one page -> k,t per line (S,lines,2)"""
    mu,sp,su,r1,r2,b1,b2=th; n=d["n"]; m=rng.normal(size=S)*sp; X=np.zeros((S,n)); x=rng.normal(size=S)*su
    for i in range(n):
        if i: r=r2 if d["st"][i] else r1; x=r*x+su*math.sqrt(max(1-r*r,0))*rng.normal(size=S)
        X[:,i]=x
    o=np.zeros((S,n,2)); last=np.zeros(S); run=np.zeros(S); q=.5**(1/h)
    for j,i in enumerate(d["ln"]):
        y=rng.random(S)<expit(mu+m+X[:,i]+d["o"][j]+b1*last+b2*run); s=np.where(y,1.,-1.); last=s; run=run*q+(1-q)*s; o[:,i,0]+=y; o[:,i,1]+=~y
    return o
