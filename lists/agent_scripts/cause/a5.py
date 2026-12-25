import io,contextlib
with contextlib.redirect_stdout(io.StringIO()): from a4 import *
import copy,sys
def simpage(Y,b,reps=20,sw=25,keep=False):
    """per page: mean over reps of lag sums; also triples by middle start; optionally one drawn order"""
    acc=np.zeros((reps,P,6));cn=np.zeros((P,6));mid=collections.defaultdict(float);mc=collections.Counter();orders=[]
    for s in Y:
        n=len(s.w);N,U=score(s,b);M=s.M.tolist();tot=s.M.sum()/2;m=tot/(n*(n-1)/2);rs=s.M.sum(1)
        rest=[(tot-x)/((n-1)*(n-2)/2) if n>3 else 0 for x in rs]; stt=[start(w) for w in s.w]
        for g in range(1,7): cn[s.p,g-1]+=max(0,n-g)
        H=lambda o:sum(U[o[i]][i] for i in range(n))+sum(N[o[i-1]][o[i]] for i in range(1,n))
        o=list(range(n));rr.shuffle(o);c=H(o)
        for r in range(reps):
            for _ in range(sw*n if r==0 else 6*n):
                i,j=rr.randrange(n),rr.randrange(n)
                if i==j: continue
                o[i],o[j]=o[j],o[i];h=H(o)
                if h<c and rr.random()>=math.exp(h-c): o[i],o[j]=o[j],o[i]
                else:c=h
            for g in range(1,7):
                if n>g: acc[r,s.p,g-1]+=sum(M[o[i]][o[i+g]]-m for i in range(n-g))
            if n>3:
                for i in range(1,n-1): mid[stt[o[i]]]+=M[o[i-1]][o[i+1]]-rest[o[i]];mc[stt[o[i]]]+=1
        orders.append(o[:])
    return acc,cn,mid,mc,orders
def realpage(Y):
    a=np.zeros((P,6))
    for s in Y:
        n=len(s.w);m=s.M.sum()/(n*(n-1))
        for g in range(1,7): a[s.p,g-1]+=sum(s.M[i,i+g]-m for i in range(n-g))
    return a
nb=np.arange(NP);po=np.arange(off["p1"],off["sim"]);use=np.r_[nb,po]
def pipeline(X,lams,reps,verbose=True):
    H0=[s for s in X if s.odd];H1=[s for s in X if not s.odd];Z0,p0=design(H0);Z1,p1=design(H1);res={}
    R=realpage(X)
    for lam in lams:
        a,b=fit(Z0,use,lam),fit(Z1,use,lam);g=1000*((ll(Z1,a)*Z1.shape[0]+ll(Z0,b)*Z0.shape[0])/(Z0.shape[0]+Z1.shape[0])+math.log(2))
        A0,c0,m0,k0,o0=simpage(H0,b,reps);A1,c1,m1,k1,o1=simpage(H1,a,reps);acc=A0+A1;cn=c0+c1;E=acc.mean(0)
        r=[bs(R[:,h],cn[:,h]) for h in range(4)];e=[bs(E[:,h],cn[:,h]) for h in range(4)];dd=[bs(R[:,h]-E[:,h],cn[:,h]) for h in range(4)]
        if verbose:
            print(f"ridge {lam}: held-out gain {g:.1f}; model lag1..4 "+" ".join(fm(x) for x in e)); print("     real minus model      "+" ".join(fm(x) for x in dd))
            print("     by middle start (held-out model prediction): "+" ".join(f"{k} {100*(m0[k]+m1[k])/(k0[k]+k1[k]):+.2f}" for k in("qo+tall","ch","sh","o+tall","tall","ol/or/o..","a","l","da","qo+other","s")),flush=True)
        res[lam]=(g,[x[0] for x in e],[x[0] for x in dd],(a,b),(H0,H1,o0,o1))
    return res
def reorder(X,H,O):
    out=[]
    for s,o in zip(H,O):
        t=copy.copy(s);t.w=[s.w[i] for i in o];t.f=[s.f[i] for i in o];t.M=s.M[np.ix_(o,o)];out.append(t)
    return out
t0=time.time();res=pipeline(X,(10,30,60,120),12);print(round(time.time()-t0),"s")
print("\nCALIBRATION: worlds made from first-order rules only (fitted in-sample, ridge 30), same pipeline, ridge 30")
Zall=design(X)[0]; ba=fit(Zall,use,30)
for k in range(4):
    _,_,_,_,o=simpage(X,ba,1,30);Y=reorder(X,X,o);r=pipeline(Y,(30,),6,False)[30];R=realpage(Y);cn=[sum(max(0,len(s.w)-g) for s in Y) for g in(1,2,3,4)]
    print(f"  world {k}: lag1..4 truth {np.round([100*R[:,h].sum()/cn[h] for h in range(4)],2)} held-out model {np.round(r[1],2)} difference {np.round(r[2],2)} gain {r[0]:.0f}",round(time.time()-t0),"s",flush=True)
