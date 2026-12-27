import sys; sys.path[:0]=["human","drawings"]
from measure import *; import common
u=lambda w:T.to_units(tuple(w)); R=defaultdict(list); INFO={}
for l in common.read("ZL"):
    R[l["page"]].append((l["first"],[u(w) if common.ok(w) else None for s in l["segs"] for w in s],len(l["segs"])>1)); INFO[l["page"]]=l["hand"]
PG={p:[(f,w) for f,w,_ in L if len(w)>=3] for p,L in R.items()}; PG={p:L for p,L in PG.items() if sum(not f for f,_ in L)>=8}
fold=lambda p:int(re.match(r"f(\d+)",p)[1])
SH={}
for g in ("home","stars","bath"):
    for i,b in enumerate(sheets(g)):
        for p in b["pages"]: SH[p["name"]]=(g,i)
key=lambda p:SH.get(p,("leaf",fold(p)))
ABC=sorted({x for L in PG.values() for _,l in L for w in l if w for x in w})
def style(p): return INFO[p] if INFO[p] in "123" else "other"
def learn(ps):
    C=defaultdict(Counter)
    for p in ps:
        for f,l in PG[p]:
            if f: continue
            for i,w in enumerate(l):
                if not w: continue
                if i==0: C["S"][w[0]]+=1
                elif i==len(l)-1: C["E"][w[-1]]+=1
                else: C["m1"][w[0]]+=1; C["m9"][w[-1]]+=1
                if i>1 and l[i-1] and i<len(l)-1: C["J"][l[i-1][-1],w[0]]+=1
                if 0<i<len(l)-1:
                    q=("#",)+w+("#",); C["B"].update(zip(q,q[1:])); C["U"].update(q[1:])
    def lr(a,b,k=2.): n,m=sum(C[a].values()),sum(C[b].values()); v=set(C[a])|set(C[b])|set(ABC); t={x:(C[a][x]+C[b][x]+.5)/(n+m+.5*len(v)) for x in v}; return {x:math.log2((C[a][x]+20*t[x])/(n+20)/((C[b][x]+20*t[x])/(m+20))) for x in v}
    J=C["J"]; A=Counter();Z=Counter()
    for (a,b),v in J.items(): A[a]+=v; Z[b]+=v
    n=J.total(); pj=lambda a,b:math.log2((J[a,b]+5*Z[b]/n)/(A[a]+5)/((Z[b]+.1)/n)) if Z[b] else 0.
    B=C["B"];BA=Counter()
    for (a,b),v in B.items(): BA[a]+=v
    U=C["U"];nu=U.total(); pb=lambda a,b:math.log2(((B[a,b]+5*(U[b]+.1)/nu)/(BA[a]+5))/((U[b]+.1)/nu))
    return lr("S","m1"),lr("E","m9"),pj,pb
_m={}
def table(p):
    k=(style(p),key(p))
    if k not in _m: _m[k]=learn([q for q in PG if style(q)==k[0] and key(q)!=k[1]])
    return _m[k]
def items(p):
    """(rule, where on page 0..1, score, chance score)"""
    S,E,pj,pb=table(p); L=PG[p]; n=len(L); o=[]; fs=Counter(l[0][0] for f,l in L if not f and l[0]); N=sum(fs.values()); M1=[w[0] for f,l in L if not f for w in l[1:-1] if w]; M9=[w[-1] for f,l in L if not f for w in l[1:-1] if w]
    s0=np.mean([S[x] for x in M1]); e0=np.mean([E[x] for x in M9]); lst=[];nxt=[]
    for f,l in L:
        if f: continue
        for i in range(2,len(l)-1):
            if l[i-1] and l[i]: lst.append(l[i-1][-1]); nxt.append(l[i][0])
    g=np.random.default_rng(0); j0=np.mean([pj(a,b) for _ in range(5) for a,b in zip(lst,g.permutation(nxt))]) if lst else 0; U=[x for f,l in L if not f for w in l[1:-1] if w for x in w+("#",)]; b0=np.mean([pb(a,b) for a,b in zip(["#"]+U,g.permutation(U))])
    for i,(f,l) in enumerate(L):
        if f: continue
        y=i/(n-1)
        if l[0]:
            o.append(("start",y,S[l[0][0]]-s0))
            if i and not L[i-1][0] and L[i-1][1][0] and N>3: a=L[i-1][1][0][0]; b=l[0][0]; o.append(("avoid",y,(fs[a]-(a==a))/(N-1)-(a==b)))
        if l[-1]: o.append(("end",y,E[l[-1][-1]]-e0))
        for k in range(2,len(l)-1):
            if l[k-1] and l[k]: o.append(("flow",y,pj(l[k-1][-1],l[k][0])-j0))
        for w in l[1:-1]:
            if w: q=("#",)+w+("#",); o.append(("order",y,np.mean([pb(a,b) for a,b in zip(q,q[1:])])-b0))
    return o
RULES=("avoid","start","end","flow","order"); NAME=dict(avoid="avoid the start above",start="special line starts",end="special line ends",flow="words flow on",order="sign order in words")
IT={p:items(p) for p in PG}
def halves_(ps,rule,cut):
    A=[];
    for p in ps:
        x=[v for r,y,v in IT[p] if r==rule and y<=cut[0]]; z=[v for r,y,v in IT[p] if r==rule and y>=cut[1]]; A.append((sum(x),len(x),sum(z),len(z)))
    return np.array(A,float)
def loss(A):
    """weights pages so that top and bottom count each page alike"""
    w=np.where((A[:,1]>0)&(A[:,3]>0),1/np.maximum(1/np.maximum(A[:,1],1)+1/np.maximum(A[:,3],1),1e-9),0); t=(w*A[:,0]/np.maximum(A[:,1],1)).sum()/w.sum(); b=(w*A[:,2]/np.maximum(A[:,3],1)).sum()/w.sum(); return t,b,100*(1-b/t)
def show(tag,ps,cut):
    g=np.random.default_rng(1); print(f"\n{tag}: {len(ps)} pages")
    for r in RULES:
        A=halves_(ps,r,cut); t,b,l=loss(A); v=[loss(A[g.integers(0,len(A),len(A))])[2] for _ in range(2000)]; lo,hi=np.percentile(v,[2.5,97.5]); print(f"  {NAME[r]:24s} top {t:.3f} bottom {b:.3f}  loss {l:+.0f}% [{lo:+.0f}, {hi:+.0f}]  {'EASY' if hi<25 else 'EFFORT' if l>=25 and lo>0 else 'undecided'}",flush=True)
if __name__=="__main__":
    a=list(PG); show("TEST 1 all pages, bottom half against top half",a,(.5,.5000001)); show("last quarter against first quarter",a,(.25,.75))
    n={p:sum(len(l) for _,l in PG[p]) for p in a}; m=sorted(a,key=lambda p:-n[p])[:len(a)//3]; show("TEST 2 longest third of pages, halves",m,(.5,.5000001))
    for h in "123": show(f"TEST 3 hand label {h}, halves",[p for p in a if INFO[p]==h],(.5,.5000001))
    print("\nstrength by hand label, all lines (one scoring table per label, learned on other sheets)")
    for h in "12345":
        q=[p for p in a if INFO[p]==h]; g=np.random.default_rng(2)
        if q: print(f"  {h}: {len(q)} pages  "+"  ".join((lambda X:"%s %.2f [%.2f,%.2f]"%(r,X[:,0].sum()/X[:,1].sum(),*np.percentile([(lambda Z:Z[:,0].sum()/Z[:,1].sum())(X[g.integers(0,len(X),len(X))]) for _ in range(1000)],[2.5,97.5])))(np.array([(sum(v for k,_,v in IT[p] if k==r),sum(1 for k,_,_ in IT[p] if k==r)) for p in q],float)) for r in RULES))
