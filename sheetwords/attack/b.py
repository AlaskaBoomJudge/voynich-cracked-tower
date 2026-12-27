"""Power with spelling flavor kept, false alarms of rival b, likeness check, one sheet at a time"""
from a import *; from concurrent.futures import ProcessPoolExecutor
def like(W,y,r,n=2000):
    """is sheet sharing left after spelling likeness (taken from common words only), quire and distance? size and p (sheets dealt only inside quires)"""
    C,v=y.C(W); t=Counter(W); F=[Counter() for _ in y.L]
    for l,w in zip(y.leaf,W):
        if t[w]>10: q="^"+w+"$"; F[l].update(q[i:i+k] for k in(2,3) for i in range(len(q)-k+1))
    V={k:i for i,k in enumerate(sorted(set().union(*F)))}; X=np.zeros((len(F),len(V)))
    for i,f in enumerate(F):
        for k,c in f.items(): X[i,V[k]]=c
    X=np.sqrt(X/X.sum(1,keepdims=True)); D=[];O=[];off=[];lab=[]
    for gi,I in enumerate(y.G):
        Z=X[I]-X[I].mean(0); Z/=np.linalg.norm(Z,axis=1,keepdims=True); s=Z@Z.T; iu=np.triu_indices(len(I),1); m=s[iu].mean(),s[iu].std()+1e-9; B=(C[I]>0).astype(float); f=B.sum(1); K=B@B.T
        for a,b in zip(*iu):
            i,j=I[a],I[b]; z=(s[a,b]-m[0])/m[1]; g=[0.]*len(y.G); g[gi]=1; D.append(g+[z,z*z,float(y.L[i][1][0]==y.L[j][1][0]),np.log(abs(y.L[i][2]-y.L[j][2]))]); O.append(K[a,b]); off.append(np.log(f[a]*f[b]+1e-9)); lab.append((i,j))
    D=np.array(D);O=np.array(O);off=np.array(off); b=np.zeros(D.shape[1]); b[:len(y.G)]=np.log(O.sum()/np.exp(off).sum())
    for _ in range(30):
        mu=np.exp(np.clip(off+D@b,-20,12)); b=b+np.linalg.solve(D.T@(D*mu[:,None])+1e-6*np.eye(len(b)),D.T@(O-mu))
    mu=np.exp(off+D@b); ix={k:i for i,k in enumerate(lab)}; prs=defaultdict(list)
    for I in y.G:
        for i in I: prs[y.L[i][0],y.L[i][1][0]].append(i)
    E=[]
    for t_ in range(n+1):
        e=[]
        for P in prs.values():
            P=sorted(P,key=lambda i:y.L[i][1]); P=[P[k] for k in r.permutation(len(P))] if t_ else P; e+=[ix[min(a,c),max(a,c)] for a,c in zip(P[::2],P[1::2])]
        E.append(O[e].sum()/mu[e].sum())
    E=np.array(E); return E[0],(1+(E[1:]>=E[0]-1e-9).sum())/(n+1),b[len(y.G)]
def plant(W,y,K,r):
    """K new two-use words, one use on each leaf of a random sheet"""
    W=W[:]; q=[k for I in y.G for k in {y.L[i][1] for i in I}]; at={y.L[i][1:]:P for i,P in enumerate(y.pos)}; ks=defaultdict(list)
    for a,b in at: ks[a].append(b)
    for k in range(K):
        s=r.choices(q,weights=[sum(len(at[s,l]) for l in ks[s]) for s in q])[0]
        for l in ks[s]: W[r.choice(at[s,l])]=f"zz{k}zz"
    return W
def pw(a):
    K,t=a; A=load("ZL"); W=[x[0] for x in A]; y=Y([x[1] for x in A]); r=random.Random(f"{K} {t}"); W=plant(halves(W,y,r),y,K,r)
    # planted words are kept whole in the rival's supply too, as real private words would be: they are cut and mixed like all others
    n0=y.st(W); X=np.array([y.st(halves(W,y,r)) for _ in range(79)]); return K,n0[0],X[:,0].mean(),(1+(X[:,0]>=n0[0]).sum())/80,like(W,y,np.random.default_rng(t),400)[1]
if __name__=="__main__":
    for w in("ZL","IT"):
        A=load(w); W=[x[0] for x in A]; y=Y([x[1] for x in A]); print(w,"after likeness, quire, distance: size %.2f p %.4f, slope of likeness %.2f"%like(W,y,np.random.default_rng(1)),flush=True)
        o,M,C=y.st(W,True); T=[]
        for X,I in zip(M,y.G):
            sh=[y.L[i][1] for i in I]; e=(X.sum()/2-sum(X[i,j] for i in range(len(I)) for j in range(i) if sh[i]==sh[j]))/(len(I)*(len(I)-2)/2); T+=[(X[i,j]-e,sh[i],e) for i in range(len(I)) for j in range(i) if sh[i]==sh[j]]
        T.sort(reverse=True); s=sum(x[0] for x in T); print("  sheets above average",sum(x[0]>0 for x in T),"of",len(T),"| share of the surplus:"," ".join(f"{k} {d/s:.0%}" for d,k,e in T[:8]))
        for bad in [[T[0][1]],[x[1] for x in T[:3]],[k for k in {x[1] for x in T} if k[0]=="T"]]:
            q=[x for x in A if x[1][1] not in bad]; z=Y([x[1] for x in q]); wq=[x[0] for x in q]; r=random.Random(3); o=z.st(wq); X=np.array([z.st(halves(wq,z,r))[0] for _ in range(199)]); print(f"  without {','.join(sorted(bad))}: {o[0]:.2f} rival b {X.mean():.2f} p {(1+(X>=o[0]).sum())/200:.3f}",flush=True)
    a={}; 
    for w in("ZL","IT"):
        a[w]=load(w); y=Y([x[1] for x in a[w]]); C,v=y.C([x[0] for x in a[w]]); inv={i:x for x,i in v.items()}; a[w]=({(inv[j],y.L[I[p]][1]) for I in y.G for p in range(len(I)) for q in range(p) if y.L[I[p]][1]==y.L[I[q]][1] for j in np.where((C[I[p]]>0)&(C[I[q]]>0))[0]})
    print("rare words on both leaves of a sheet: ZL",len(a["ZL"]),"IT",len(a["IT"]),"in both readings",len(a["ZL"]&a["IT"]))
    with ProcessPoolExecutor(4) as p: R=list(p.map(pw,[(K,t) for K in(0,20,40,80,160) for t in range(24)]))
    for K in(0,20,40,80,160):
        q=np.array([x for x in R if x[0]==K]); print(f"planted {K:3d} private words on a mixed-halves text: size {q[:,1].mean():.2f} rival b {q[:,2].mean():.2f}; seen by rival b {np.mean(q[:,3]<=.05):.0%}, by likeness check {np.mean(q[:,4]<=.05):.0%}")
