from a import *
print("(5) CONJOINT HALVES. leaf = mean of its clear pages; same quire and same label only")
def leaves(P,val):
    L=defaultdict(list); [L[leaf(p)].append(val(p)) for p in P]; return {k:np.mean(v) for k,v in L.items()}
for lim in (1,1.25,1.4):
    P=[p for p in pages(lim) if p!="f54r"]; L=leaves(P,ang.get); info={leaf(p):(I[p]["Q"],int(I[p]["B"]),H(p),I[p]["F"]) for p in P}
    def pairs(info):
        c=[];n=[];o=[]
        for a,b in combinations(L,2):
            x,y=info[a],info[b]
            if x[0]!=y[0] or x[2]!=y[2]: continue
            d=abs(L[a]-L[b])
            (c if x[1]==y[1] else o).append(d)
            if abs(x[1]-y[1])==1: n.append(d)
        return c,n,o
    c,n,o=pairs(info); # redraw quires' sheets by jackknife-free bootstrap over sheets
    ks=sorted({v[:2] for v in info.values()}); bs=[]
    for _ in range(2000):
        w=Counter(ks[i] for i in g.integers(0,len(ks),len(ks))); C=[];N=[]
        for a,b in combinations(L,2):
            x,y=info[a],info[b]
            if x[0]!=y[0] or x[2]!=y[2]: continue
            d=abs(L[a]-L[b])
            if x[1]==y[1]: C+=[(d,w[x[:2]])]
            else: N+=[(d,w[x[:2]]*w[y[:2]])]
        C=np.array(C);N=np.array(N); bs.append((N[:,0]@N[:,1])/N[:,1].sum()-(C[:,0]@C[:,1])/C[:,1].sum())
    # shuffle: leaves dealt again to sheets in the same quire and label
    st=np.mean(o)-np.mean(c); z=[]; gp=defaultdict(list); [gp[v[0],v[2]].append(k) for k,v in info.items()]
    for _ in range(3000):
        L0=dict(L); 
        for v in gp.values():
            for k,x in zip(v,g.permutation([L0[k] for k in v])): L[k]=x
        cc,nn,oo=pairs(info); z.append(np.mean(oo)-np.mean(cc)); L.update(L0)
    print(f"  cut {lim}: conjoint gap {np.mean(c):.1f} ({len(c)}), next sheet {np.mean(n):.1f} ({len(n)}), any other sheet in quire {np.mean(o):.1f} ({len(o)}); others minus conjoint {st:+.1f} [{np.percentile(bs,2.5):+.1f}, {np.percentile(bs,97.5):+.1f}], shuffle p one-sided {np.mean(np.array(z)>=st-1e-9):.3f}")
    # page level: which pages of a sheet agree
    r=defaultdict(list)
    s=defaultdict(dict); [s[S(p)].__setitem__((I[p]["F"],p[-1]),ang[p]) for p in P]
    for k,v in s.items():
        for (x,y) in combinations(v,2):
            t="same leaf" if x[0]==y[0] else ("same face of the sheet (r+v)" if x[1]!=y[1] else "other face"); r[t].append(abs(v[x]-v[y]))
    pp=[abs(ang[a]-ang[b]) for a,b in combinations(P,2) if H(a)==H(b) and I[a]["Q"]==I[b]["Q"] and S(a)!=S(b)]; print("     page pairs, mean gap:",{k:"%.1f (%d)"%(np.mean(v),len(v)) for k,v in r.items()},"other sheet same quire %.1f (%d)"%(np.mean(pp),len(pp)),"other quire %.1f"%np.mean([abs(ang[a]-ang[b]) for a,b in combinations(P,2) if H(a)==H(b) and I[a]["Q"]!=I[b]["Q"]]))
print("\nshares of page variance (nested, label removed, REML-free method: covariances of page pairs), cut 1.25")
def comp(P):
    m={h:np.mean([ang[p] for p in P if H(p)==h]) for h in {H(p) for p in P}}; e={p:ang[p]-m[H(p)] for p in P}; c=defaultdict(list)
    for a,b in combinations(P,2):
        if H(a)==H(b): c["leaf" if leaf(a)==leaf(b) else "sheet" if S(a)==S(b) else "quire" if I[a]["Q"]==I[b]["Q"] else "far"].append(e[a]*e[b])
    v=np.mean([x*x for x in e.values()]); return {k:round(np.mean(c[k])/v,2) for k in ("leaf","sheet","quire","far")},round(v**.5,1)
P=[p for p in pages(1.25) if p!="f54r"]; print("  all:",comp(P)); 
for h in "123": print("  label",h,comp([p for p in P if H(p)==h]))
print("\nPLANT: give both halves of a sheet a shared shift of spread s (sheets of label 1-3); how often is shuffle p<.05? cut 1.25")
info={leaf(p):(S(p),I[p]["Q"]+H(p)) for p in P}; base=leaves(P,ang.get); K_=list(base); y0=np.array([base[k] for k in K_]); sh=np.array([info[k][0] for k in K_]); qu=np.array([info[k][1] for k in K_]); i,j=np.triu_indices(len(K_),1); ok=qu[i]==qu[j]; i,j=i[ok],j[ok]; cj=sh[i]==sh[j]; idx=[np.where(qu==q)[0] for q in set(qu)]; us={s:n for n,s in enumerate(sorted(set(sh)))}; si=np.array([us[s] for s in sh])
def T(y): d=abs(y[i]-y[j]); return d[~cj].mean()-d[cj].mean()
def perm(y):
    z=y.copy()
    for k in idx: z[k]=y[g.permutation(k)]
    return z
for s in (0,3,5,7,10):
    h=0
    for _ in range(300):
        y=perm(y0)+g.normal(0,s,len(us))[si]; o=T(y); h+=(1+sum(T(perm(y))>=o for _ in range(199)))/200<=.05
    print(f"  spread {s}: {100*h/300:.0f}%")
