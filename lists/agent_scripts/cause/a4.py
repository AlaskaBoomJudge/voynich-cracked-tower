"""A x A' : baseline free of the middle word; then order model fitted on real lines."""
from lib import *
from a2f import start,end
from scipy.sparse import csr_matrix
from scipy.optimize import minimize
import time
X=voy();A,pg=allpairs(X);names=list(pg);P=len(names)
SIM=[]
for s in X:
    n=len(s.w); m=np.zeros((n,n)); 
    for i in range(n):
        for j in range(i): m[i,j]=m[j,i]=like(s.w[i],s.w[j])
    s.M=m; s.p=pg[s.page]; s.odd=leaf(s.page)%2; SIM.append(m)
def triples(Y=X,ms=SIM):
    out=[]
    for s,m in zip(Y,ms):
        n=len(s.w)
        if n<4: continue
        tot=m.sum()/2; rs=m.sum(1)
        for i in range(n-2):
            rest=(tot-rs[i+1])/((n-1)*(n-2)/2); out.append((s.p,s.odd,m[i,i+2]-rest,s.w[i+1]))
    return out
T=triples(); tp=np.array([t[0] for t in T]);to=np.array([t[1] for t in T]);tr=np.array([t[2] for t in T]);tw=[t[3] for t in T]
f=lambda m:bs(np.bincount(tp[m],tr[m],P),np.bincount(tp[m],minlength=P))
al=np.ones(len(T),bool); print("lag 2, baseline = line's pairs without the middle word:",fm(f(al)))
from scipy.stats import norm
for t,g,mn in(("start",start,100),("end",end,100),("word",lambda w:w,90)):
    F=np.array([g(w) for w in tw]); print("MIDDLE "+t); K=[k for k,c in collections.Counter(F).most_common(30) if c>=mn]
    for k in K:
        m=F==k;b=f(m);o=f(~m);z=(b[0]-o[0])/math.hypot(b[3],o[3]); print(f"  {k:10s} {fm(b)} n {m.sum():5d} z vs others {z:+.1f} (corrected p {min(1,len(K)*2*norm.sf(abs(z))):.3f}) | odd {100*tr[m&(to==1)].mean():+.2f} even {100*tr[m&(to==0)].mean():+.2f}")
# ---------- order model
sidx={k:i for i,k in enumerate(sorted({start(w) for s in X for w in s.w}))};eidx={k:i for i,k in enumerate(sorted({end(w) for s in X for w in s.w}))}
cnt=collections.Counter(w for s in X for w in s.w);wtop={w:i for i,(w,_) in enumerate(cnt.most_common(40))}
ns,ne=len(sidx),len(eidx);ln=lambda w:min(len(units(w)),7)-1
blocks=[("ss",ns*ns),("es",ne*ns),("se",ns*ne),("ee",ne*ne),("ll",49),("wl_s",40*ns),("wr_e",40*ne),("same",1)]
off={};o=0
for b,k in blocks: off[b]=o;o+=k
NP=o # neighbour params
posk=ns+ne+7; off["p1"]=o;o+=posk;off["p2"]=o;o+=posk;off["sim"]=o;o+=6;D=o
print("parameters",D)
for s in X:
    s.f=[(sidx[start(w)],eidx[end(w)],ln(w),wtop.get(w,-1)) for w in s.w]
def nbf(s,a,b):
    x,y=s.f[a],s.f[b]; r=[off["ss"]+x[0]*ns+y[0],off["es"]+x[1]*ns+y[0],off["se"]+x[0]*ne+y[1],off["ee"]+x[1]*ne+y[1],off["ll"]+x[2]*7+y[2]]
    if x[3]>=0:r.append(off["wl_s"]+x[3]*ns+y[0])
    if y[3]>=0:r.append(off["wr_e"]+y[3]*ne+x[1])
    if s.w[a]==s.w[b]:r.append(off["same"])
    return r
def phi(s,o):
    """sparse dict of features for order o"""
    d=collections.defaultdict(float);n=len(o)
    for a,b in zip(o,o[1:]):
        for k in nbf(s,a,b): d[k]+=1
    for i,a in enumerate(o):
        u=(s.st+i)/max(1,s.N-3)*2-1; x=s.f[a]
        for k in(x[0],ns+x[1],ns+ne+x[2]): d[off["p1"]+k]+=u; d[off["p2"]+k]+=u*u
    for g in range(1,7):
        for i in range(n-g): d[off["sim"]+g-1]+=s.M[o[i],o[i+g]]
    return d
rr=random.Random(1)
def design(Y):
    R,C,V,pp=[],[],[],[];t=0
    for s in Y:
        n=len(s.w); base=phi(s,list(range(n))); prs=[(i,j) for i in range(n) for j in range(i+1,n)]
        if len(prs)>14: prs=rr.sample(prs,14)
        for i,j in prs:
            if s.w[i]==s.w[j]: continue
            o=list(range(n));o[i],o[j]=j,i;q=phi(s,o)
            for k in set(base)|set(q):
                v=base.get(k,0)-q.get(k,0)
                if v: R.append(t);C.append(k);V.append(v)
            t+=1;pp.append(s.p)
    return csr_matrix((V,(R,C)),shape=(t,D)),np.array(pp)
def fit(Z,use,lam):
    Q=Z[:,use]; L=lam*np.ones(len(use)); L[use>=off["sim"]]=.01
    def fun(b):
        e=Q@b; return np.logaddexp(0,-e).sum()+(L*b*b).sum()/2, -(Q.T@(1/(1+np.exp(e))))+L*b
    r=minimize(fun,np.zeros(len(use)),jac=True,method="L-BFGS-B",options=dict(maxiter=400)); b=np.zeros(D);b[use]=r.x;return b
def ll(Z,b): return -np.logaddexp(0,-(Z@b)).mean()
def score(s,b):
    n=len(s.w); G=[None]*7
    N=np.array([[sum(b[k] for k in nbf(s,x,y)) if x!=y else 0 for y in range(n)] for x in range(n)])+b[off["sim"]]*s.M
    U=np.zeros((n,n))
    for a in range(n):
        for i in range(n):
            u=(s.st+i)/max(1,s.N-3)*2-1; x=s.f[a]; U[a,i]=sum(b[off["p1"]+k]*u+b[off["p2"]+k]*u*u for k in(x[0],ns+x[1],ns+ne+x[2]))
    return N.tolist(),U.tolist()
def sim(Y,b,reps=6,sw=25):
    acc=np.zeros((reps,6));cn=np.zeros(6); g2=b[off["sim"]+1]
    for s in Y:
        n=len(s.w);N,U=score(s,b);M=s.M.tolist();m=s.M.sum()/(n*(n-1))
        for g in range(1,7): cn[g-1]+=max(0,n-g)
        def H(o):
            h=0
            for i in range(n):
                h+=U[o[i]][i]
                if i: h+=N[o[i-1]][o[i]]
                if g2 and i>1: h+=g2*M[o[i-2]][o[i]]
            return h
        o=list(range(n));rr.shuffle(o);c=H(o)
        for r in range(reps):
            for _ in range(sw*n if r==0 else 8*n):
                i,j=rr.randrange(n),rr.randrange(n)
                if i==j: continue
                o[i],o[j]=o[j],o[i];h=H(o)
                if h<c and rr.random()>=math.exp(h-c): o[i],o[j]=o[j],o[i]
                else:c=h
            for g in range(1,7):
                if n>g: acc[r,g-1]+=sum(M[o[i]][o[i+g]]-m for i in range(n-g))
    q=100*acc/cn; return q.mean(0),q.std(0)
if __name__=="__main__":
    t0=time.time(); H0=[s for s in X if s.odd];H1=[s for s in X if not s.odd]
    Z0,p0=design(H0);Z1,p1=design(H1);print("rows",Z0.shape,Z1.shape,round(time.time()-t0),"s",flush=True)
    nb=np.arange(NP);po=np.arange(off["p1"],off["sim"]);sm=np.arange(off["sim"],D)
    print("\nheld-out gain per swap (nats over coin flip), fit one half, test on other; ridge chosen for neighbour model")
    sets={"place":po,"neighbour":np.r_[nb],"place+neighbour":np.r_[nb,po],"place+neigh+sim1":np.r_[nb,po,sm[:1]],"place+neigh+sim1+sim2":np.r_[nb,po,sm[:2]],"place+neigh+sim1..6":np.r_[nb,po,sm],"sim1..6 only":sm,"place+sim1..6":np.r_[po,sm]}
    fits={}
    for t,u in sets.items():
        best=None
        for lam in((1,3,10,30) if t!="sim1..6 only" else (.01,)):
            a,b=fit(Z0,u,lam),fit(Z1,u,lam);g=(ll(Z1,a)*Z1.shape[0]+ll(Z0,b)*Z0.shape[0])/(Z0.shape[0]+Z1.shape[0])+math.log(2)
            if best is None or g>best[0]:best=(g,lam,a,b)
        fits[t]=best;print(f"  {t:24s} gain {1000*best[0]:.2f} mnats ridge {best[1]}  sim coefs odd {np.round(best[2][sm],2)} even {np.round(best[3][sm],2)}",flush=True)
    # test: gain from sim2 on held-out by page
    a,b=fits["place+neigh+sim1"],fits["place+neigh+sim1+sim2"]
    dl=np.r_[-np.logaddexp(0,-(Z1@b[2]))+np.logaddexp(0,-(Z1@a[2])),-np.logaddexp(0,-(Z0@b[3]))+np.logaddexp(0,-(Z0@a[3]))];pp=np.r_[p1,p0]
    x=bs(np.bincount(pp,dl,P),np.bincount(pp,minlength=P),scale=1000);print("  adding likeness two apart, held-out gain mnats/swap",fm(x))
    print("\nLikeness excess by lag, orders drawn from the fitted model, each line keeps its own words")
    print("  real             ",np.round([100*excess(A,simv(X,A),g)[0].sum()/excess(A,simv(X,A),g)[1].sum() for g in range(1,7)],2))
    for t in("place","neighbour","place+neighbour","place+neigh+sim1","place+neigh+sim1+sim2"):
        for nm,(b0,b1) in(("held-out",(fits[t][3],fits[t][2])),("in-sample",(fits[t][2],fits[t][3]))):
            r0=sim(H0,b0);r1=sim(H1,b1);w0=sum(len(s.w)-2 for s in H0);w1=sum(len(s.w)-2 for s in H1); print(f"  {t:22s} {nm:9s}",np.round((r0[0]*w0+r1[0]*w1)/(w0+w1),2),"sd",np.round(np.sqrt((r0[1]*w0)**2+(r1[1]*w1)**2)/(w0+w1),2),round(time.time()-t0),"s",flush=True)
