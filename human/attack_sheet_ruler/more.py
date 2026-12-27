"""Leftovers: uneven scatter as an excuse for A; outlier-proof versions of B; skin side; how big a face effect is needed; pairs in the other order."""
import sys; sys.path[:0]=["human/attack_sheet_ruler"]
from retest import *; from math import comb
print("A if some sheets are just steadier than others (no shared angle). Page scatter drawn per sheet, spread s on log scale; 1500 books each")
L=leaves(E); T=A(L); v=np.array(list(L.values())); sh=T.shuf(999,r); real=T.pub(T.d(v),T.same); d=T.d(v); lab=T.lab; u=np.unique(lab)
for sd in (0,.3,.6,1.0):
    g=[];p=[]
    for _ in range(1500):
        sc={a:np.exp(r.normal(0,sd)) for a in u}; x=r.normal(0,1,len(v))*np.array([sc[a] for a in lab]); dd=np.abs(x[T.i]-x[T.j]); k=7.3/dd[~T.same].mean(); o=T.pub(dd*k,T.same); g.append(o); 
        if _<400: p.append(T.p(x*k,sh)[1])
    p=np.array(p); print(f"   s={sd}: p<.05 in {np.mean(p<.05):.3f}, p<=.002 in {np.mean(p<=.002):.3f}; gap as big as the real {real:.2f}: {np.mean(np.array(g)>=real):.4f}")
# signed agreement: correlation of the two leaves after quire-label mean; steadiness alone cannot make it
def icc(v,same,T):
    x=v.copy()
    for q in T.G: x[q]=gap(v[q],cm(v[q]))
    big=np.isin(T.g,[g for g,q in enumerate(T.G) if len(set(T.lab[q]))>1]); i,j=T.i[same&big],T.j[same&big]; return 2*(x[i]*x[j]).sum()/(x[i]**2+x[j]**2).sum()
o=icc(v,T.same,T); print(f"   two leaves of a sheet move together after quire-label mean: correlation {o:+.2f}; shuffled p {(1+sum(icc(v,q,T)>=o for q in sh))/1000:.4f}")
# sign-flip null for steadiness: each leaf's offset from its quire mean gets a random sign
x=v.copy()
for q in T.G: x[q]=gap(v[q],cm(v[q]))
z=[]
for _ in range(4000): y=x*r.choice([-1,1],len(x)); z.append(T.pub(T.d(y),T.same))
print(f"   random signs for each leaf's offset (keeps every leaf's own unsteadiness): gap as big as the real one p {(1+sum(np.array(z)>=T.pub(T.d(x),T.same)))/4001:.4f}")
print("\nB, outlier-proof")
for n,V in (("old",OLD),("EDGES",E)):
    for tag,keep in (("all",lambda p:True),("no middle sheets",lambda p:not inner(S(p)))):
        k,M=mat(build(V,keep)); D=pairs(M).sum(-1); D=D[np.isfinite(D).all(1)]; N=len(D); rk=D.argsort(1).argsort(1); w=(rk[:,0]==0).sum(); pw=sum(comb(N,q)*2**(N-q) for q in range(w,N+1))/3**N; s=rk[:,0].sum(); q=r.integers(0,3,(50000,N)).sum(1); lg=np.log(D+1); c=r.integers(0,3,(20000,N)); pl=np.mean(lg[np.arange(N),c].sum(1)<=lg[:,0].sum()); o3=np.array([(D[np.arange(N),r.integers(0,3,(20000,N))].sum(1)).min()]); T3=D.sum(0); mn=np.array([D[np.arange(N)[:,None],np.argsort(r.random((N,3)),1)].sum(0).min() for _ in range(5000)]); print(f"   {n:5s} {tag:17s} {N} sheets: closest in {w} (chance {N/3:.0f}) p {pw:.3f}; ranks p {np.mean(q<=s):.3f}; log distance p {pl:.3f}; allowing for any of the 3 pairings winning p {np.mean(mn<=T3[0]):.3f}")
print("\nskin side: if hair or flesh side did it, inner minus outer face should flip sign from one sheet to the next in the quire")
for n,V in (("old",OLD),("EDGES",E)):
    k,M=mat(build(V)); dd={kk:gap(cm([m[1],m[2]]),cm([m[0],m[3]])) for kk,m in zip(k,M) if np.isfinite(m).all()}; q=[(dd[a],dd[b]) for a in dd for b in dd if a[0]==b[0] and int(b[1])==int(a[1])+1]; q=np.array(q); f=np.array(list(dd.values())); print(f"   {n}: inner minus outer mean {f.mean():+.1f} (sd {f.std():.1f}, {len(f)} sheets); neighbours in the quire: product corr {(q[:,0]*q[:,1]).sum()/np.sqrt((q[:,0]**2).sum()*(q[:,1]**2).sum()):+.2f} from {len(q)} pairs")
print("\nfacing pages in the open book, different sheets, same label, against all other pairs of the same quire and label")
for n,V in (("old",OLD),("EDGES",E)):
    P=[p for p in V if re.match(r"f\d+[rv]$",p) and p in I and I[p].get("B") and I[p].get("H")]; a=[];b=[]
    for p in P:
        for q in P:
            if S(p)[0]==S(q)[0] and S(p)!=S(q) and I[p]["H"]==I[q]["H"] and p[-1]=="v" and q[-1]=="r": (a if fo(q)==fo(p)+1 else b).append(abs(gap(V[p],V[q])))
    print(f"   {n}: facing {np.mean(a):.1f} ({len(a)}), other {np.mean(b):.1f}")
print("\nplanted face effect on the EDGES page layout (sheet 6, page 4): other two minus face, and power at p<.05")
k,M=mat(build(E)); has=np.isfinite(M)
for fs in (0,1,2,3,4):
    g=[];p=[]
    for _ in range(500):
        n=len(k); f=r.normal(0,fs,(n,2)); X=r.normal(0,6,(n,1))+r.normal(0,4,(n,4))+f[:,[0,1,1,0]]; X[~has]=np.nan; b=B(X,r,400,boot=False); D=pairs(X); g.append(np.nanmean(D[:,1:])-np.nanmean(D[:,0])); p.append(b["p"])
    print(f"   face spread {fs}: gap {np.mean(g):+.2f} (90% {np.percentile(g,5):+.1f} to {np.percentile(g,95):+.1f}), found {np.mean(np.array(p)<.05):.2f}")
