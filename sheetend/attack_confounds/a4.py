from base import *
sys.path.insert(0,"order");sys.path.append("order/attack")
from core import it2a
IT={n:[(l,0,0) for l in L] for g in it2a().values() for ps in g.values() for n,L in ps}
rng=np.random.default_rng(8);K=list(F)[1:]
def rates(k,gs,P): 
    o={}
    U=toks(F[k],gs,P);r=resid(U)
    for p in pages(U,r): o[p["name"]]=p["R"]/p["n"]
    return o
def pagefit(P,C):
    """P page dicts, C page x cov (per page). take covariates out by word-weighted least squares inside each group; returns new page dicts"""
    o=[]
    for g in sorted({p["g"] for p in P}):
        I=[i for i,p in enumerate(P) if p["g"]==g]; n=np.array([P[i]["n"] for i in I],float);y=np.array([P[i]["R"] for i in I])/n; X=np.c_[np.ones(len(I)),C[I]];W=n[:,None]
        b=np.linalg.pinv(X.T@(W*X))@(X.T@(n*y)); f=X@b
        o+=[dict(P[i],R=P[i]["R"]-P[i]["n"]*v) for i,v in zip(I,f)]
    return o
def quick(P):
    a=b=c=d=e=h=0
    for p,q in itertools.combinations(P,2):
        if p["g"]!=q["g"] or p["leaf"]==q["leaf"]: continue
        x,y=p["R"]*q["R"],p["n"]*q["n"]
        if p["sheet"]==q["sheet"]: a+=x;b+=y
        else: c+=x;d+=y
    return a/b-c/d
print("== 12 does the sheet likeness of -ain live in the other choices? placebo = same covariates moved between leaves inside the group (r/v kept)")
for rd,src in(("ZL",PG),("IT2a",IT)):
  for gs in("PMS","S","M"):
    U=toks(gs=gs,pages=src);P=pages(U,resid(U)); nm=[p["name"] for p in P]
    cov={k:rates(k,gs,src) for k in K}; cov["lines"]={n:float(len(src[n])) for n in nm};cov["words"]={n:float(sum(len(l[0]) for l in src[n])) for n in nm}
    base=quick(P)
    def perm():
        o=list(range(len(P)))
        for g in gs:
            Q=defaultdict(dict)
            for i,p in enumerate(P):
                if p["g"]==g: Q[p["leaf"]][p["side"]]=i
            full=[l for l in Q if len(Q[l])==2]; z=[full[i] for i in rng.permutation(len(full))]
            for a,b in zip(full,z):
                for s in "rv": o[Q[a][s]]=Q[b][s]
        return o
    for lab,ks in [(k,[k]) for k in K]+[("all four",K),("lines",["lines"]),("words",["words"])]:
        C=np.array([[cov[k].get(n,0) for k in ks] for n in nm]); Q=pagefit(P,C); v=quick(Q); e=exact(Q,samples=50000); q=np.array([quick(pagefit(P,C[perm()])) for _ in range(500 if rd=="ZL" else 200)])
        print(f"  {rd} {gs:4s} minus {lab:9s} {base:+.3f} -> {v:+.3f} (p of the rest {e[1]:.3f}); placebo median {np.median(q):+.3f}, 5% {np.percentile(q,5):+.3f}, falls this low {(1+(q<=v).sum())/(len(q)+1):.3f}",flush=True)
print("== 13 pages in bathing/stars: raw page-rate correlations -ain with others (Pearson, group mean off), one lead page out")
for gs in "SM":
    a=rates("ain",gs,PG)
    for k in K:
        b=rates(k,gs,PG);N=sorted(set(a)&set(b));x=np.array([a[n] for n in N]);y=np.array([b[n] for n in N]);c=np.corrcoef(x,y)[0,1];l=[np.corrcoef(np.delete(x,i),np.delete(y,i))[0,1] for i in range(len(N))]
        q=np.array([np.corrcoef(x,rng.permutation(y))[0,1] for _ in range(5000)]); lv=sorted({lf(n) for n in N}); ag=lambda r:np.array([np.mean([r[n] for n in N if lf(n)==v]) for v in lv]); s=np.array(lv); shs=defaultdict(list)
        for n in N: shs[META[n]["B"]].append(n)
        sr=lambda r:np.array([np.mean([r[n] for n in v]) for v in shs.values()])
        print(f"  {gs} ain~{k}: pages {c:+.2f} p {(1+(abs(q)>=abs(c)).sum())/5001:.4f}, one page out {min(l):+.2f}..{max(l):+.2f}; leaves {np.corrcoef(ag(a),ag(b))[0,1]:+.2f}; sheets {np.corrcoef(sr(a),sr(b))[0,1]:+.2f}")
print("== 14 inside pages only: does place matter? x on each feature, page mean taken off, x shuffled inside pages")
T=toks()
ft=dict(first=lambda t:t["pos"]==0,last=lambda t:t["fromend"]==0,last_in_full_line=lambda t:t["fromend"]==0 and t["full"]>.85,par_first=lambda t:t["ps"],par_last=lambda t:t["pe"],par_line=lambda t:min(t["pline"],6),width=lambda t:t["full"],words=lambda t:t["nw"],xpos=lambda t:t["xpos"])
pg=[t["page"] for t in T];x=np.array([t["x"] for t in T],float);I=[np.array([i for i,p in enumerate(pg) if p==n]) for n in dict.fromkeys(pg)]
Z=np.array([[float(f(t)) for f in ft.values()] for t in T]);y=x.copy()
for i in I: Z[i]-=Z[i].mean(0);y[i]-=y[i].mean()
q=[]
for _ in range(4000):
    w=y.copy()
    for i in I:w[i]=w[i][rng.permutation(len(i))]
    q.append(w@Z)
q=np.array(q);v=y@Z
for j,k in enumerate(ft): print(f"  {k:18s} change per unit {v[j]/(Z[:,j]**2).sum():+.3f} p both ways {(1+(abs(q[:,j])>=abs(v[j])).sum())/4001:.4f}")
print("== 15 is the page rate a step or a slide? planted slide along the lines in today's page order (OU, length fitted to page/leaf likeness) v planted step per page")
def near(P):
    a=b=c=d=0
    for p in P:
        L=np.array([(l,)+tuple(v[:2]) for l,v in sorted(p["L"].items())]);D=abs(L[:,0][:,None]-L[:,0]);X=np.outer(L[:,1],L[:,1]);Y=np.outer(L[:,2],L[:,2]);m=(D>0)&(D<=3);f=D>3;a+=X[m].sum();b+=Y[m].sum();c+=X[f].sum();d+=Y[f].sum()
    return a/b-c/d
def half(P):
    s=np.zeros((2,2,2)); M={(p["g"],p["leaf"],p["side"]):p for p in P}
    def h(p): 
        N=len(PG[p["name"]]); return [np.sum([v[:2] for l,v in p["L"].items() if ((l+.5)/N>=.5)==k] or [[0,0]],0) for k in(0,1)]
    for (g,l,sd),p in M.items():
        if sd=="r" and (g,l,"v") in M:
            A,B=h(p),h(M[g,l,"v"])
            for i in(0,1):
                for j in(0,1): s[i,j]+=(A[i][0]*B[j][0],A[i][1]*B[j][1])
    r=s[...,0]/s[...,1]; return r[1,0]-r.mean()
for g in "SM":
    U=toks(gs=g);P=pages(U,resid(U));m=np.mean([t["x"] for t in U]);sd=(m*(1-m))**.5; real=(near(P),half(P)); order=sorted({t["page"] for t in U},key=lambda n:(lf(n),n[-1])); st={};c=0
    for n in order: st[n]=c;c+=len(PG[n])+1
    t0=np.array([st[t["page"]]+t["line"] for t in U]); pi=np.array([order.index(t["page"]) for t in U])
    for kind,LL in(("slide 70 lines",70),("slide 150 lines",150),("step",0)):
        R=[]
        for _ in range(300):
            if LL:
                e=rng.normal(size=c);s=[e[0]];a=np.exp(-1/LL)
                for v in e[1:]: s.append(a*s[-1]+(1-a*a)**.5*v)
                f=np.array(s)[t0]
            else: f=rng.normal(size=len(order))[pi]
            z=(rng.random(len(U))<np.clip(m+.46*sd*f,.02,.98)).astype(int); V=[dict(t,x=int(b)) for t,b in zip(U,z)]; Q=pages(V,resid(V));R.append((near(Q),half(Q)))
        R=np.array(R); print(f"  {g} real: near lines minus far {real[0]:+.3f}, bottom->top minus mean {real[1]:+.3f} | {kind}: near {np.percentile(R[:,0],[5,50,95]).round(3)} bottom->top {np.percentile(R[:,1],[5,50,95]).round(3)}; runs with near this low {(R[:,0]<=real[0]).mean():.3f}",flush=True)
print("== 16 second leaf, all groups; other choices; recto v verso")
for k in F:
  for g in "SMP":
    U=toks(F[k],g);r=np.array([t["x"] for t in U],float);v=[]
    for s in sorted({t["sheet"] for t in U}):
        l=sorted({t["leaf"] for t in U if t["sheet"]==s});v.append(np.mean([t["x"] for t in U if t["leaf"]==l[1]])-np.mean([t["x"] for t in U if t["leaf"]==l[0]]))
    v=np.array(v);q=np.array([(np.array(e)*v).mean() for e in itertools.product((1,-1),repeat=len(v))])
    w=np.array([np.mean([t["x"] for t in U if t["leaf"]==l and t["side"]=="v"])-np.mean([t["x"] for t in U if t["leaf"]==l and t["side"]=="r"]) for l in sorted({t["leaf"] for t in U}) if len({t["side"] for t in U if t["leaf"]==l})==2]);q2=(rng.choice([-1,1],(5000,len(w)))*w).mean(1)
    print(f"  {k:6s}{g} second minus first leaf {v.mean():+.3f} lower {(v<0).sum()}/{len(v)} p both {(abs(q)>=abs(v.mean())-1e-9).mean():.3f} | verso minus recto {w.mean():+.3f} p {(abs(q2)>=abs(w.mean())-1e-9).mean():.3f}")
