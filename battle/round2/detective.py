"""Judge 2. A trained classifier told only: these chunks are real, these are fake. Nobody picks the habits it uses.
Chunk = a page, or a piece of a long page, of about 150 words (whole lines). Features = every sign, pair and triple by place in the word, joins over spaces,
signs by place in the line and paragraph, likeness of neighbors, page sums. Learner = ridge logistic regression (dual form), each family of features weighted alike.
Leave one sheet out: train on all other judged sheets, then compare the real and fake chunks of the sheet left out."""
from kit import *
from functools import lru_cache
FAM=("signs by place","pairs","triples","joins","line and paragraph place","neighbors","page sums")
hide=lambda l:[w for w in l if not any(u[0] in "{@" for u in w)]
def chunks_(t,size=150,rare=False,par=True):
    """-> [(sheet number, [(ps, words)])]; words with rare signs are left out unless rare=True (two outside programs cannot write them)"""
    o=[]
    for bi,b in enumerate(t):
        for p in b["pages"]:
            L=[(ps and par,l if rare else hide(l)) for ps,l in p["lines"]]; L=[(a,l) for a,l in L if l]; n=sum(len(l) for _,l in L); k=max(1,round(n/size)); c=0; G=[[] for _ in range(k)]
            for a,l in L: G[min(k-1,int(k*(c+len(l)/2)/max(n,1)))].append((a,l)); c+=len(l)
            o+=[(bi,g) for g in G if sum(len(l) for _,l in g)>=50]
    return o
@lru_cache(200000)
def wv(w):
    q=("#",)+w+("#",); c=Counter(zip(q,q[1:])); n=math.sqrt(sum(v*v for v in c.values())); return {k:v/n for k,v in c.items()}
@lru_cache(400000)
def cos(a,b):
    A,B_=wv(a),wv(b); return sum(v*B_.get(k,0) for k,v in A.items())
@lru_cache(400000)
def one(a,b):
    if a==b or abs(len(a)-len(b))>1: return False
    if len(a)==len(b): return sum(x!=y for x,y in zip(a,b))==1
    if len(a)>len(b): a,b=b,a
    return any(b[:i]+b[i+1:]==a for i in range(len(b)))
def ent(c): n=sum(c.values()); return -sum(v/n*math.log2(v/n) for v in c.values())
def feats(L):
    """one chunk -> {(family, name): value}; rates are square-rooted so that rare and common signs weigh alike"""
    W=[w for _,l in L for w in l]; n=len(W); f={}
    def rate(fam,c,tot):
        for k,v in c.items(): f[fam,k]=math.sqrt(v/max(tot,1))
    a=Counter()
    for w in W: a.update([("any",u) for u in w]); a.update([("1st",w[0]),("last",w[-1])]); len(w)>2 and a.update([("2nd",w[1]),("2nd last",w[-2])]); [a.update([("lone",w)]) for _ in [0] if len(w)==1]
    rate(0,a,n); rate(1,Counter(p for w in W for p in zip(("#",)+w,w+("#",))),n); rate(2,Counter(p for w in W for q in [("#",)+w+("#",)] for p in zip(q,q[1:],q[2:])),n)
    J=[(x,y) for _,l in L for x,y in zip(l,l[1:])]; rate(3,Counter((x[-1],y[0]) for x,y in J),len(J))
    A=[l for ps,l in L if ps]; Z=[l for ps,l in L if not ps]; M=[w for l in Z for w in l[1:-1]]
    for tag,X in (("line start",[l[0] for l in Z]),("2nd word of line",[l[1] for l in Z if len(l)>2]),("line end",[l[-1] for l in Z if len(l)>1]),("paragraph start",[l[0] for l in A]),("rest of top line",[w for l in A for w in l[1:]])):
        if not X: continue
        c=Counter((tag,"first",w[0]) for w in X); c.update((tag,"last",w[-1]) for w in X); c.update((tag,"has",u) for w in X for u in set(w)); rate(4,c,len(X)); f[4,(tag,"length")]=np.mean([len(w) for w in X])
    g=lambda k,v:f.__setitem__((5,k),float(v))
    for lab,D in (("1",(1,)),("2",(2,)),("3 to 5",(3,4,5)),("6 to 12",range(6,13)),("13 to 25",range(13,26))):
        P=[(W[i],W[i+d]) for d in D for i in range(n-d)]
        if P: g(("likeness, words apart",lab),np.mean([cos(x,y) for x,y in P])); g(("same word, apart",lab),math.sqrt(np.mean([x==y for x,y in P]))); g(("one sign off, apart",lab),math.sqrt(np.mean([one(x,y) for x,y in P])))
    for d in (1,2,3,5):
        P=[(x,y,abs(i-j)) for (_,p),(_,q) in zip(L,L[d:]) for i,x in enumerate(p) for j,y in enumerate(q)]
        if P: g(("likeness, lines below",d),np.mean([cos(x,y) for x,y,_ in P])); q=[cos(x,y) for x,y,k in P if k<=1]; q and g(("likeness, right below",d),np.mean(q)); g(("same first sign, lines below",d),np.mean([p[0][0]==q[0][0] for (_,p),(_,q) in zip(L,L[d:])]))
    r=[(len(x),len(y)) for x,y in J]; x,y=np.array(r,float).T; g("length goes with next length",np.corrcoef(x,y)[0,1] if x.std() and y.std() else 0); g("ends alike",np.mean([a_[-1]==b[-1] for a_,b in J])); g("starts alike",np.mean([a_[0]==b[0] for a_,b in J]))
    c=Counter(W); S_=Counter(u for w in W for u in w); h=lambda k,v:f.__setitem__((6,k),float(v)); v=sorted(c.values(),reverse=True); le=np.array([len(w) for w in W])
    h("different words",len(c)/n); h("words used once",v.count(1)/n); h("top word",v[0]/n); h("top five words",sum(v[:5])/n); h("mean length",le.mean()); h("spread of length",le.std()); h("sign entropy",ent(S_)); h("pair entropy",ent(Counter(p for w in W for p in zip(w,w[1:])))-ent(S_)); h("word entropy",ent(c)-math.log2(n))
    for k in range(1,10): h(("share of length",k),math.sqrt(np.mean(le==k)))
    h("words one sign from another",np.mean([any(one(a_,b) for b in c) for a_ in c])); h("start entropy",ent(Counter(w[0] for w in W))); h("end entropy",ent(Counter(w[-1] for w in W)))
    return f
class Space:
    """turns chunk features into numbers; kinds seen in under 3 chunks of the pool are dropped (labels are not looked at)"""
    def __init__(s,F): c=Counter(k for f in F for k in f); s.k=sorted((k for k,v in c.items() if v>=3),key=repr); s.i={k:i for i,k in enumerate(s.k)}; s.fam=np.array([k[0] for k in s.k])
    def __call__(s,F):
        X=np.zeros((len(F),len(s.k)),np.float32)
        for r,f in enumerate(F):
            for k,v in f.items():
                j=s.i.get(k)
                if j is not None: X[r,j]=v
        return X
def scale(X,fam,w,keep):
    """middle and spread from the training chunks only, both sides counted alike; every family gets the same total weight"""
    m=(X*w[:,None]).sum(0)/w.sum(); sd=np.sqrt(((X-m)**2*w[:,None]).sum(0)/w.sum()); ok=(sd>1e-6)&keep; k=np.zeros(X.shape[1]); 
    for g in range(len(FAM)):
        j=ok&(fam==g)
        if j.any(): k[j]=1/(sd[j]*math.sqrt(j.sum()))
    return m,k
def fit(X,y,w,lam):
    """ridge logistic regression by Newton steps on the kernel; returns training weights (dual) and the constant"""
    n=len(y); K=X@X.T; a=np.zeros(n); b=0.; t=np.where(y>0,1.,0.)
    for _ in range(12):
        z=K@a+b; p=1/(1+np.exp(-np.clip(z,-30,30))); h=np.maximum(w*p*(1-p),1e-6); r=z+(w*(t-p))/h; A=np.zeros((n+1,n+1)); A[:n,:n]=K+np.diag(lam/h); A[:n,n]=1; A[n,:n]=1; s=np.linalg.solve(A,np.r_[r,0]); d=np.abs(s[:n]-a).max(); a,b=s[:n],s[n]
        if d<1e-4: break
    return a,b
def auc(p,q): return float((p[:,None]>q[None]).mean()+.5*(p[:,None]==q[None]).mean())
def loso(Xr,gr,Xf,gf,fam,lam=.03,tf=None,keep=None):
    """Xr, gr: real chunks and their sheets; Xf, gf: fake ones; tf: text number of each fake chunk (strong form: learn from even texts, test on odd, and the other way round).
    -> per sheet (right answers, pairs)"""
    keep=np.ones(Xr.shape[1],bool) if keep is None else keep; o=[]
    for s in sorted(set(gr)&set(gf)):
        a,n=0.,0
        for h in ((None,) if tf is None else (0,1)):
            i=gr!=s; j=gf!=s; q=gf==s
            if h is not None: j=j&(tf%2==h); q=q&(tf%2!=h)
            X=np.r_[Xr[i],Xf[j]]; y=np.r_[np.ones(i.sum()),-np.ones(j.sum())]; w=np.r_[np.full(i.sum(),.5/i.sum()),np.full(j.sum(),.5/j.sum())]; w=w*2*i.sum(); m,k=scale(X,fam,w,keep); Z=(X-m)*k; d,b=fit(Z,y,w,lam); B_=(Z.T@d); f=lambda V:((V-m)*k)@B_
            r=(~i).sum()*q.sum(); a+=auc(f(Xr[~i]),f(Xf[q]))*r; n+=r
        o.append((s,a/n if n else np.nan,n))
    return o
def total(o): return float(np.average([x[1] for x in o],weights=[x[2] for x in o]))
