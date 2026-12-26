from base import *
rng=np.random.default_rng(3); T=toks()
def ctab(gs="PMS",f=F["ain"]): 
    U=toks(f,gs); return pages(U,resid(U))
print("== 7 drift v sheet: likeness by how far apart the leaf numbers are (stars and bathing, same-leaf left out)")
P0=ctab()
for g in "SMP":
    N=defaultdict(lambda:[0,0,0]); z=[0,0]
    for p,q in itertools.combinations([p for p in P0 if p["g"]==g],2):
        if p["leaf"]==q["leaf"]: continue
        d=abs(p["leaf"][1]-q["leaf"][1]); k=("sheet" if p["sheet"]==q["sheet"] else "other",d); a,b=p["R"]*q["R"],p["n"]*q["n"]; N[k][0]+=a;N[k][1]+=b
    print(g," ".join(f"{k[0]}{k[1]}:{v[0]/v[1]:+.3f}" for k,v in sorted(N.items())))
print("sheet stat after taking a leaf-order trend out (leaf residual on leaf number, 1..3 powers, page-weighted), same exact test")
for deg in(1,2,3):
    for g in("PMS","S","M"):
        U=toks(gs=g); v={k:sorted({t["leaf"] for t in U if t["g"]==k}) for k in g}
        def c(t): x=v[t["g"]].index(t["leaf"])/len(v[t["g"]])-.5; return [x**i for i in range(1,deg+1)]
        show(f"drift power {deg}, {g}",U,resid(U,c))
print("next-door leaves (other sheet) likeness, against leaves put in random order inside each group, whole leaves kept")
def adj(P,perm,which):
    a=b=c=d=0
    for g in {p["g"] for p in P}:
        Q=[p for p in P if p["g"]==g]; U=sorted({p["leaf"] for p in Q}); E=[(i,j) for i,j in itertools.combinations(range(len(U)),2) if U[j][1]-U[i][1]==1 and next(p["sheet"] for p in Q if p["leaf"]==U[i])!=next(p["sheet"] for p in Q if p["leaf"]==U[j])]
        o=rng.permutation(len(U)) if perm else np.arange(len(U)); A=np.zeros((len(U),2,2))
        for p in Q: A[U.index(p["leaf"]),"rv".index(p["side"])]=(p["R"],p["n"])
        A=A[o]
        for i,j in E:
            if which=="facing": x,y=A[i,1],A[j,0]
            else: x,y=A[i].sum(0),A[j].sum(0)
            a+=x[0]*y[0];b+=x[1]*y[1]
        S=A.sum(1); c+=(S[:,0].sum()**2-(S[:,0]**2).sum())/2;d+=(S[:,1].sum()**2-(S[:,1]**2).sum())/2
    return a/b-c/d
for w in("facing","whole leaf"):
    for g in("PMS","S","M"):
        P=ctab(g); v=adj(P,0,w); q=np.array([adj(P,1,w) for _ in range(5000)]); print(f"  {w:10s} {g:4s} {v:+.3f} p {(1+(q>=v).sum())/5001:.4f}")
print("facing beyond the leaves themselves: each leaf randomly turned over (r<->v), 4096+ ways")
def turn(P,perm):
    a=b=0
    for g in {p["g"] for p in P}:
        Q=[p for p in P if p["g"]==g];A={}
        for p in Q: A.setdefault(p["leaf"],{})[p["side"]]=(p["R"],p["n"])
        sh={p["leaf"]:p["sheet"] for p in Q}
        for l in A:
            if perm and rng.random()<.5: A[l]={k:v for k,v in zip("rv",(A[l].get("v",(0,0)),A[l].get("r",(0,0))))}
        for l in A:
            m=(l[0],l[1]+1)
            if m in A and sh[m]!=sh[l]: x=A[l].get("v",(0,0));y=A[m].get("r",(0,0));a+=x[0]*y[0];b+=x[1]*y[1]
    return a/b
for g in("PMS","S","M"):
    P=ctab(g);v=turn(P,0);q=np.array([turn(P,1) for _ in range(10000)]); print(f"  {g:4s} {v:+.3f} mean turned {q.mean():+.3f} p {(q>=v-1e-9).mean():.4f}")
print("== 8 one flavor or many? page level, cross-likeness of choice a and b (same page, words that carry both choices left in; then lines split odd/even so no word is shared)")
K=list(F); 
def half(P,odd): return {(p["g"],p["name"]):(sum(v[0] for l,v in p["L"].items() if l%2==odd),sum(v[1] for l,v in p["L"].items() if l%2==odd)) for p in P}
for gs in("PMS","S","M"):
    U={k:ctab(gs,F[k]) for k in K}; H={k:(half(U[k],0),half(U[k],1)) for k in K}; names=[(p["g"],p["name"]) for p in U["ain"]]; G=np.array([n[0] for n in names])
    def cov(a,b,o=None):
        # average of rate(a, odd lines)*rate(b, even lines) and the reverse, group mean of page rates taken off, equal page weight
        s=0
        for i,j in((0,1),(1,0)):
            f=lambda k,i: np.array([H[k][i].get(n,(0,0))[0]/max(H[k][i].get(n,(0,0))[1],1) for n in names])
            x,y=f(a,i),f(b,j)
            for g in set(G): x[G==g]-=x[G==g].mean();y[G==g]-=y[G==g].mean()
            if o is not None:y=y[o]
            s+=(x*y).mean()/2
        return s
    C=np.array([[cov(a,b) for b in K] for a in K]); d=np.sqrt(np.maximum(np.diag(C),1e-9)); print(gs,"variance of true page rates (0-1 residual units)",dict(zip(K,np.diag(C).round(3)))); 
    pv=np.ones((5,5))
    os_=[]
    for _ in range(2000):
        o=np.arange(len(G))
        for g in set(G): I=np.where(G==g)[0];o[I]=I[rng.permutation(len(I))]
        os_.append(o)
    ev=np.linalg.eigvalsh(C/np.outer(d,d))[::-1]
    for i,j in itertools.combinations(range(5),2):
        q=np.array([cov(K[i],K[j],o) for o in os_]); pv[i,j]=(1+(abs(q)>=abs(C[i,j])).sum())/2001
    print("   noise-free correlation, (p both ways):"," ".join(f"{K[i]}~{K[j]} {C[i,j]/d[i]/d[j]:+.2f}({pv[i,j]:.3f})" for i,j in itertools.combinations(range(5),2))); print("   eigenvalues of that table",ev.round(2),"(one shared axis would be 5 0 0 0 0; separate 1 1 1 1 1)")
print("-ain sheet likeness after the page rates of the other four choices are taken out (linear)")
for gs in("PMS","S"):
    U=toks(gs=gs); R={k:{p["name"]:p["R"]/p["n"] for p in ctab(gs,F[k])} for k in K[1:]}
    show("minus other four, "+gs,U,resid(U,lambda t:[R[k][t["page"]] for k in K[1:]]))
print("same tests on each choice, incl. facing"); 
for k in K:
    for gs in("PMS","S","M"): U=toks(F[k],gs); show(f"{k} {gs}",U)
print("== 9 top to bottom, bottom to top")
def slope(T,sg=None):
    s=[]
    for n in dict.fromkeys(t["page"] for t in T):
        Q=[t for t in T if t["page"]==n]; f=np.array([t["frac"] for t in Q])-.5;x=np.array([t["x"] for t in Q],float)
        if len(Q)>9: s.append((n,((f-f.mean())*(x-x.mean())).sum(),((f-f.mean())**2).sum()))
    return s
for g in("PMS","S","M","P"):
    s=slope(toks(gs=g)); a=np.array([v[1] for v in s]);b=np.array([v[2] for v in s]); q=(rng.choice([-1,1],(20000,len(a)))*a).sum(1); z=[v[1]/v[2] for v in s]
    print(f"  {g:4s} change of -aiin rate top to bottom {a.sum()/b.sum():+.3f}, p both ways {(abs(q)>=abs(a.sum())).mean():.3f}, pages up {sum(v>0 for v in z)}/{len(z)}")
def like2(P,U,w=lambda t:1):
    return
def part(T,r,k):
    D=defaultdict(lambda:[0.,0])
    for t,v in zip(T,r):
        h=int(t["frac"]*k); D[(t["page"],h)][0]+=v;D[(t["page"],h)][1]+=1
    return D
for g in("PMS","S","M"):
  U=toks(gs=g);r=resid(U)
  for k in(2,3):
    D=part(U,r,k); pg=sorted({t["page"] for t in U},key=lambda n:(lf(n),side(n))); gg={t["page"]:t["g"] for t in U}; sh={t["page"]:t["sheet"] for t in U}
    def L(prs,i,j): a=sum(D[p,i][0]*D[q,j][0] for p,q in prs);b=sum(D[p,i][1]*D[q,j][1] for p,q in prs);return a/b if b else np.nan
    rv=[(p,p[:-1]+"v") for p in pg if p[-1]=="r" and p[:-1]+"v" in pg]; fc=[(p,f"f{lf(p)+1}r") for p in pg if p[-1]=="v" and f"f{lf(p)+1}r" in pg and sh[p]!=sh[f"f{lf(p)+1}r"] and gg[p]==gg[f"f{lf(p)+1}r"]]
    for nm,pr in(("recto->verso",rv),("facing v->r",fc)):
        M=np.array([[L(pr,i,j) for j in range(k)] for i in range(k)]); 
        # chance: flip top/bottom... of each page independently
        c=0;v=M[k-1,0]-M[0,k-1]; q=[]
        for _ in range(3000):
            f={p:rng.random()<.5 for p in pg}; e=lambda p,i:k-1-i if f[p] else i
            s=lambda i,j:sum(D[p,e(p,i)][0]*D[t,e(t,j)][0] for p,t in pr)/max(sum(D[p,e(p,i)][1]*D[t,e(t,j)][1] for p,t in pr),1)
            q.append(s(k-1,0)-np.mean([s(i,j) for i in range(k) for j in range(k)]))
        w=M[k-1,0]-M.mean(); print(f"  {g} {nm} ({len(pr)}) parts of page {k}: rows=first page top..bottom, cols=second page top..bottom {M.round(3).tolist()} | bottom->top minus average {w:+.3f} p {np.mean(np.array(q)>=w):.3f}",flush=True)
print("likeness of lines by distance inside a page (page rate itself taken out would be flat)")
for g in "SM":
    U=toks(gs=g);r=resid(U);N=defaultdict(lambda:[0.,0]); 
    for p in pages(U,r):
        for (i,a),(j,b) in itertools.combinations(sorted(p["L"].items()),2): k=min((j-i-1)//3*3+1 if j-i>3 else j-i,31); k=k if k<10 else 10 if k<16 else 16 if k<25 else 25; N[k][0]+=a[0]*b[0];N[k][1]+=a[1]*b[1]
    print(" ",g," ".join(f"{k}+:{v[0]/v[1]:+.3f}" for k,v in sorted(N.items())))
    def near(sh):
        a=b=c=d=0
        for p in pages(U,r):
            I=np.array(sorted(p["L"])); V=np.array([p["L"][i][:2] for i in I]); V=V[rng.permutation(len(V))] if sh else V
            D=abs(I[:,None]-I); X=np.outer(V[:,0],V[:,0]);Y=np.outer(V[:,1],V[:,1]);m=(D>0)&(D<=3);f=D>3; a+=X[m].sum();b+=Y[m].sum();c+=X[f].sum();d+=Y[f].sum()
        return a/b-c/d
    v=near(0);q=np.array([near(1) for _ in range(1000)]);print(f"   within 3 lines minus farther {v:+.3f} p {(1+(q>=v).sum())/1001:.4f}")
print("== 10 second leaf lower?")
for rd in("rate","minus lines on page"):
  for g in("S","M","P"):
    U=toks(gs=g); r=resid(U,(lambda t:[t["NL"]]) if rd!="rate" else None); d={}
    for s in sorted({t["sheet"] for t in U}):
        ls=sorted({t["leaf"] for t in U if t["sheet"]==s}); sd=np.sqrt(np.mean([t["x"] for t in U])*(1-np.mean([t["x"] for t in U])))
        m=[np.mean([v for t,v in zip(U,r) if t["leaf"]==l])*sd for l in ls]; d[s[1]]=m[1]-m[0]
    v=np.array(list(d.values())); q=np.array([(np.array(e)*v).mean() for e in itertools.product((1,-1),repeat=len(v))])
    print(f"  {rd:20s} {g}",{k:round(x,2) for k,x in d.items()},f"mean {v.mean():+.3f}, lower {(v<0).sum()}/{len(v)}, exact p lower {(q<=v.mean()+1e-9).mean():.3f}, both ways {(abs(q)>=abs(v.mean())-1e-9).mean():.3f}")
U=toks(gs="S");L=sorted({t["leaf"][1] for t in U});R=np.array([np.mean([t["x"] for t in U if t["leaf"][1]==l]) for l in L]);print("  stars leaf rates",dict(zip(L,R.round(2))))
