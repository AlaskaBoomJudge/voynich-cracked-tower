import sys; sys.path.insert(0,"order"); from lib import *
B=["plants B, scribe 2","bathing, scribe 2","stars, scribe 3"]; A=["plants A, scribe 1","jars, scribe 1"]
def ain(w): return [(1,w[:-4])] if w.endswith("aiin") else [(0,w[:-3])] if w.endswith("ain") else []
def last(a,b): return lambda w: [(1,w[:-2])] if w.endswith(a) else [(0,w[:-2])] if w.endswith(b) else []
def sign(a,b): return lambda w: [(int(c==a),w[:i]+"_"+w[i+1:]) for i,c in enumerate(w) if c in a+b]
CH={"-aiin/-ain":ain,"-ar/-al":last("ar","al"),"-or/-ol":last("or","ol"),"k/t":sign("k","t"),"ch/sh":sign("C","S")}
def load(names,f,G=None,stem=False):
    """per group: list of pages dict(sheet,leaf,name,L=[(sum residual,count,sum resid^2) per line]) residuals scaled to variance 1"""
    G=G or groups(); out=[]
    for g in names:
        P=[(s,key(n)[0],n,[[y for w in l for y in f(w)] for l in L]) for s,ps in G[g].items() for n,L in ps]
        X=[y for p in P for l in p[3] for y in l]; m=np.mean([x for x,_ in X]); c=defaultdict(list)
        for x,t in X: c[t].append(x)
        r=lambda t: np.mean(c[t]) if stem and len(c[t])>4 else m
        var=np.mean([(r(t))*(1-r(t)) for _,t in X])
        out.append([dict(sheet=s,leaf=(s,lf),name=n,L=[(sum(x-r(t) for x,t in l)/var**.5,len(l),sum((x-r(t))**2 for x,t in l)/var) for l in Ls]) for s,lf,n,Ls in P])
        for p in out[-1]: p["R"]=sum(a for a,_,_ in p["L"]); p["n"]=sum(b for _,b,_ in p["L"])
    return out
def table(D):
    N=defaultdict(float); W=defaultdict(float)
    def add(k,a,b): N[k]+=a; W[k]+=b
    for P in D:
        byname={p["name"]:p for p in P}
        for p in P:
            for R,n,q in p["L"]: add("line",(R*R-q)/2,n*(n-1)/2)
            add("page",(p["R"]**2-sum(R*R for R,_,_ in p["L"]))/2,(p["n"]**2-sum(n*n for _,n,_ in p["L"]))/2)
        for p,q in itertools.combinations(P,2):
            k="leaf" if p["leaf"]==q["leaf"] else "sheet" if p["sheet"]==q["sheet"] else "far"; add(k,p["R"]*q["R"],p["n"]*q["n"])
            a,b=sorted((p,q),key=lambda p:key(p["name"]))
            if k=="far" and key(a["name"])[1]=="v" and key(b["name"])==(key(a["name"])[0]+1,"r"): add("facing",p["R"]*q["R"],p["n"]*q["n"])
    z=N["far"]/W["far"]; return {k:N[k]/W[k]-z for k in("line","page","leaf","sheet","facing") if W[k]}
def pairs_test(D,level,T=20000,seed=1):
    """level sheet: leaves dealt anew into sheets in the group. level leaf: pages of a sheet dealt anew into leaves"""
    rng=np.random.default_rng(seed); Z=[]
    for P in D:
        if level=="sheet":
            U=sorted({p["leaf"] for p in P}); R=np.array([sum(p["R"] for p in P if p["leaf"]==u) for u in U]); n=np.array([sum(p["n"] for p in P if p["leaf"]==u) for u in U]); g=[u[0] for u in U]
            I=[(i,j) for i,j in itertools.combinations(range(len(U)),2) if g[i]==g[j]]; Z.append([(R,n,np.array(I))])
        else:
            z=[]
            for s in {p["sheet"] for p in P}:
                Q=[p for p in P if p["sheet"]==s]; Q.sort(key=lambda p:str(p["leaf"])); I=[(i,j) for i,j in itertools.combinations(range(len(Q)),2) if Q[i]["leaf"]==Q[j]["leaf"]]
                if I: z.append((np.array([p["R"] for p in Q]),np.array([p["n"] for p in Q]),np.array(I)))
            Z.append(z)
    def stat(perm):
        a=b=c=d=0
        for z in Z:
            for R,n,I in z:
                o=rng.permutation(len(R)) if perm else np.arange(len(R)); r,m=R[o],n[o]
                x=(r[I[:,0]]*r[I[:,1]]).sum(); y=(m[I[:,0]]*m[I[:,1]]).sum(); a+=x;b+=y; c+=(R.sum()**2-(R*R).sum())/2-x; d+=(n.sum()**2-(n*n).sum())/2-y
        return a/b-c/d
    v=stat(0); q=np.array([stat(1) for _ in range(T)]); return v,(1+(q>=v-1e-12).sum())/(T+1),(v-q.mean())/q.std()
def page_test(D,T=4000,seed=2):
    """lines dealt anew among the pages of a sheet"""
    rng=np.random.default_rng(seed); S=[]
    for P in D:
        for s in {p["sheet"] for p in P}:
            Q=[p for p in P if p["sheet"]==s]; L=np.array([(a,b) for p in Q for a,b,_ in p["L"]]); e=np.cumsum([0]+[len(p["L"]) for p in Q])[:-1]; S.append((L,e))
    def st(perm):
        x=y=0
        for L,e in S:
            M=L[rng.permutation(len(L))] if perm else L; t=np.add.reduceat(M,e); x+=(t[:,0]**2).sum()-(L[:,0]**2).sum(); y+=(t[:,1]**2).sum()-(L[:,1]**2).sum()
        return x/y
    v=st(0); q=np.array([st(1) for _ in range(T)]); return v,(1+(q>=v).sum())/(T+1),(v-q.mean())/q.std()
def show(lab,D,T=20000):
    t=table(D); s=pairs_test(D,"sheet",T); l=pairs_test(D,"leaf",min(T,5000)); p=page_test(D,2000)
    print(f"{lab:34s} n {sum(q['n'] for P in D for q in P):5d} | "+" ".join(f"{k} {v:+.3f}" for k,v in t.items())+f" | sheet p {s[1]:.4f} z {s[2]:.1f}; leaf p {l[1]:.4f} z {l[2]:.1f}; page p {p[1]:.4f} z {p[2]:.1f} | share {t['sheet']/t['page']:.2f}",flush=True); return t
if __name__=="__main__":
    D=load(B,ain); show("MAIN three B groups",D)
    for g in B+A: show(g,load([g],ain),5000)
    show("A together",load(A,ain),5000); show("stem check, B",load(B,ain,stem=True))
    for k,f in CH.items():
        if k!="-aiin/-ain": show(k+", B",load(B,f),5000); show(k+", B, stem",load(B,f,stem=True),5000)
    for g in B:
        print("\n"+g)
        for s,ps in groups()[g].items(): print(" ",s," ".join("%s %d/%d=%.2f"%(n,sum(x for x,_ in y),len(y),sum(x for x,_ in y)/max(1,len(y))) for n,L in ps for y in [[z for l in L for w in l for z in ain(w)]]))
    # power: pure sheet effect with SD = sqrt(same-page likeness * var)
    t=table(D); rng=np.random.default_rng(5); G=groups()
    for share in(1,.5,.2,0):
        hit=0; sh=[]
        for r in range(500):
            E=[]
            for P,g in zip(D,B):
                m=np.mean([x for ps in G[g].values() for _,L in ps for l in L for w in l for x,_ in ain(w)]); v=max(t["page"],0)*m*(1-m)
                a={s:rng.normal(0,(share*v)**.5) for s in {p["sheet"] for p in P}}; Q=[]
                for p in P:
                    q=np.clip(m+a[p["sheet"]]+rng.normal(0,((1-share)*v)**.5),.02,.98); k=rng.binomial(p["n"],q); Q.append(dict(p,x=k))
                M=sum(p["x"] for p in Q)/sum(p["n"] for p in Q)
                for p in Q: p["R"]=(p["x"]-p["n"]*M)/(M*(1-M))**.5
                E.append(Q)
            s=pairs_test(E,"sheet",300,r); hit+=s[1]<.05; sh.append(s[0]/t["page"])
        print("planted sheet share",share,"found",hit/500,"measured share 10/50/90%",np.round(np.percentile(sh,[10,50,90]),2),flush=True)
