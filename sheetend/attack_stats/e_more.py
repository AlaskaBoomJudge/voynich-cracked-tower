"""drift v sheet by Laplace likelihood; mirror pairs; page edge v line distance; style A power; other B sheets"""
from data import *; from b_perm import prep,pagetest,leaves
def lap(P,comp):
    """log likelihood, binomial pages, normal effects with covariance comp (group means normal SD 3)"""
    y=np.array([p["y"] for p in P],float); n=np.array([p["n"] for p in P],float); C=comp+1e-6*np.eye(len(y)); I=np.linalg.inv(C); x=np.zeros(len(y))
    for _ in range(60):
        q=1/(1+np.exp(-x)); w=n*q*(1-q); d=np.linalg.solve(I+np.diag(w),y-n*q-I@x); x=x+d*min(1,2/np.abs(d).max())
        if np.abs(d).max()<1e-8: break
    q=1/(1+np.exp(-x)); return (y*x-n*np.log1p(np.exp(x))).sum()-x@I@x/2-np.linalg.slogdet(np.eye(len(y))+C@np.diag(n*q*(1-q)))[1]/2
def fit(P,parts):
    from scipy.optimize import minimize
    n=len(P); eq=lambda f:np.array([[float(f(p)==f(q)) for q in P] for p in P]); g=eq(lambda p:p["g"]); fo=np.array([p["f"] for p in P]); d=np.abs(fo[:,None]-fo)
    ctr={"plantsB":40.5,"bathing":79.5,"stars":109.5}; dep=np.array([abs(p["f"]-ctr.get(p["g"],0)) for p in P]); dd=np.abs(dep[:,None]-dep)
    M=dict(sheet=eq(lambda p:(p["g"],p["s"])),leaf=eq(lambda p:p["f"]),page=np.eye(n)); best=None
    lens=[1,2,4,8,16] if "drift" in parts or "depth" in parts else [0]
    for L in lens:
        A=[M[k] if k in M else g*np.exp(-(d if k=="drift" else dd)/L) for k in parts]
        f=lambda t:-lap(P,9*g+sum(np.exp(2*a)*m for a,m in zip(t,A)))
        o=minimize(f,[-.7]*len(parts),method="L-BFGS-B",bounds=[(-5,1.3)]*len(parts))
        if best is None or -o.fun>best[0]: best=(-o.fun,L,np.round(np.exp(o.x),2))
    return best
def drift(rd):
    P=[p for p in load(Bg,rd) if p["n"]>0]
    for lab,Q in(("B",P),("stars",[p for p in P if p["g"]=="stars"]),("bathing",[p for p in P if p["g"]=="bathing"])):
        print("\n",rd,lab)
        for parts in(["page"],["leaf","page"],["sheet","page"],["sheet","leaf","page"],["drift","page"],["drift","leaf","page"],["drift","sheet","page"],["drift","sheet","leaf","page"],["depth","leaf","page"]):
            b=fit(Q,parts); print("   %-28s logL %.2f  length %s SDs %s"%("+".join(parts),b[0],b[1],b[2]),flush=True)
def mirror(rd):
    for g,lo,hi in(("stars",214,224),("bathing",154,164)):
        D=prep([p for p in load([g],rd) if p["n"]>0]); F,R,n,s=leaves(D[g]); w=lambda I:sum(R[i]*R[j] for i,j in I)/sum(n[i]*n[j] for i,j in I); k=range(len(F)); z=w([(i,j) for i in k for j in range(i) if s[i]!=s[j]])
        print(rd,g,"likeness of leaves whose numbers add to c:",{c:(round(w(I)-z,3),len(I)) for c in range(lo,hi+1) for I in [[(i,j) for i in k for j in range(i) if F[i]+F[j]==c]]},"| by distance",{c:round(w(I)-z,3) for c in range(1,8) for I in [[(i,j) for i in k for j in range(i) if F[i]-F[j]==c]] if I})
def edge(rd):
    P=load(["stars","bathing"],rd); N=Counter();W=Counter(); B=[(1,4),(5,9),(10,19),(20,29),(30,60)]
    for g in("stars","bathing"):
        Q=[p for p in P if p["g"]==g]; m=sum(p["y"] for p in Q)/sum(p["n"] for p in Q); v=m*(1-m)
        for f in {p["f"] for p in Q}:
            S=sorted([p for p in Q if p["f"]==f],key=lambda p:p["side"]); L=[(i,j,l) for i,p in enumerate(S) for j,l in enumerate(p["L"])]; 
            for a in range(len(L)):
                for b in range(a+1,len(L)):
                    k=next((x for x in B if x[0]<=b-a<=x[1]),None)
                    if k and L[a][2][1] and L[b][2][1]:
                        u=(k,"same page" if L[a][0]==L[b][0] else "over the page edge"); r=lambda l:l[0]-m*l[1]; N[u]+=r(L[a][2])*r(L[b][2])/v; W[u]+=L[a][2][1]*L[b][2][1]
    print("\n",rd,"word likeness by line distance, recto then verso of one leaf"); [print("  ",k,round(N[k]/W[k],3),"word pairs",W[k]) for k in sorted(N)]
def powerA():
    r=np.random.default_rng(3); P=[p for p in load(Ag) if p["n"]>0]; mu={g:math.log(a/(1-a)) for g in Ag for a in [sum(p["y"] for p in P if p["g"]==g)/sum(p["n"] for p in P if p["g"]==g)]}
    print()
    for sp,ss in((0,0),(.3,0),(.5,0),(.67,0),(1,0),(.67,.74),(.25,.25)):
        h=0
        for i in range(200):
            a={s:r.normal(0,ss) for s in sorted({p["s"] for p in P})}; Q=[]
            for p in P: n=p["L"][:,1]; Q.append(dict(p,L=np.stack([r.binomial(n,1/(1+np.exp(-mu[p["g"]]-a[p["s"]]-r.normal(0,sp)))),n],1)))
            h+=pagetest(Q,200,i)[3]<.05
        print("style A page test, planted page SD",sp,"sheet SD",ss,"found",h/200,flush=True)
def other():
    T=dict(J["PG"]); P=defaultdict(list)
    for n,L in T.items():
        m=J["meta"][n]; a=re.match(r"f(\d+)([rv])",n)
        if m.get("L")!="B" or not a or (m.get("H"),m.get("I")) in(("2","H"),("2","B"),("3","S")) or n=="f115r": continue
        x=[w[-4:]=="aiin" for l,_,_ in L for w in l if re.search(r"(?<!i)i{1,2}n$",w) and re.search(r"aii?n$",w)]
        if x: P[(m.get("H"),m.get("I"),str(m.get("Q"))+str(m.get("B")))].append((n,sum(x),len(x)))
    print("\nother style B pages"); [print("  ",k,*["%s %d/%d"%x for x in v]) for k,v in P.items()]
if __name__=="__main__":
    for rd in("ZL","IT2a"): mirror(rd); edge(rd); drift(rd)
    powerA(); other()
