"""Claims A and B with the new rulers. Cuts fixed from word-half agreement before any sheet was looked at: EDGES strength >= .26, CHORD >= .04."""
import sys; sys.path[:0]=["human/attack_sheet_ruler"]
from tests import *
R=json.load(open("human/attack_sheet_ruler/pages.json")); F=json.load(open("human/attack_pen_ruler/main.json")); r=np.random.default_rng(7); c95=lambda q:"[%+.1f, %+.1f]"%tuple(np.nanpercentile(q,[2.5,97.5]))
OLD={p:F[p]["text"][0] for p in F if F[p].get("text") and F[p]["text"][1]>=1.25}; E={p:x["edge"] for p,x in R.items() if x["edge_s"]>=.26}; CH={p:x["chord"] for p,x in R.items() if x["chord_s"]>=.04}
def lineA(n,V,circ=True,extra=lambda p:"",N=4000):
    L=leaves(V,circ,extra); T=A(L,circ); v=np.array(list(L.values())); 
    if T.same.sum()<4 or (~T.same).sum()<4: print(f"  {n:42s} too few"); return
    sh=T.shuf(N,r); d=T.d(v); o,p=T.p(v,sh); f,pf=T.p(v,sh,"fair"); z=T.boot(v,1500,r); q=2 if circ else 3; big=[g for g in T.G if len({T.lab[i] for i in g})>1]
    print(f"  {n:42s} same {d[T.same].mean():.{q}f} ({T.same.sum()}) others {d[~T.same].mean():.{q}f}  gap {o:+.{q}f} [{np.percentile(z[2],2.5):+.{q}f}, {np.percentile(z[2],97.5):+.{q}f}] p {p:.4f} | inside quires {f:+.{q}f} p {pf:.4f}",flush=True)
def lineB(n,V,circ=True,keep=lambda p:True,N=20000):
    k,M=mat(build(V,keep)); 
    if len(k)<4: return
    b=B(M,r,N,circ); s=1 if circ else 100; print(f"  {n:42s} face {b['m'][0]*s:.1f} leaf {b['m'][1]*s:.1f} neither {b['m'][2]*s:.1f} | other two minus face {b['others']*s:+.2f} [{b['dO'][0]*s:+.2f}, {b['dO'][1]*s:+.2f}] leaf-face [{b['dl'][0]*s:+.1f}, {b['dl'][1]*s:+.1f}] neither-face [{b['dn'][0]*s:+.1f}, {b['dn'][1]*s:+.1f}] | {b['full']} full sheets, closest {b['best'].tolist()}, p {b['p']:.4f}",flush=True); return b["p"]
def res(V,cov,circ=True):
    """take out straight-line dependence on page covariates (inside hand labels)"""
    P=[p for p in V if p in I and I[p].get("H")]; h=[I[p]["H"] for p in P]; m=cm([V[p] for p in P]) if circ else 0; y=np.array([gap(V[p],m) if circ else V[p] for p in P]); X=np.column_stack([[g==a for g in h] for a in sorted(set(h))]+[[f(p) for p in P] for f in cov]).astype(float); X[:,-len(cov):]-=X[:,-len(cov):].mean(0); X[:,-len(cov):]/=X[:,-len(cov):].std(0)+1e-9; b=np.linalg.lstsq(X,y,rcond=None)[0]; return dict(zip(P,y-X[:,-len(cov):]@b[-len(cov):]+m)),1-np.var(y-X@b)/np.var(y-X[:,:-len(cov)]@np.linalg.lstsq(X[:,:-len(cov)],y,rcond=None)[0])
def classes(key):
    """same letter mix on every page: angle in each kind of word (with i / with ee,ed / other gallows / rest), minus the book's average for that kind"""
    a=np.array([[np.nan if x is None else x for x in R[p][key]] for p in E]); mu=np.array([cm(q[np.isfinite(q)]) for q in a.T]); d=gap(a,mu); ok=np.isfinite(d).sum(1)>=3; return {p:40+np.nanmedian(d[i]) for i,p in enumerate(E) if ok[i]}
def upl():
    a=np.array([[np.nan if x is None else x for x in R[p]["upl"]] for p in E],float); d=a-np.nanmean(a,0); return {p:np.nanmean(d[i]) for i,p in enumerate(E) if np.isfinite(d[i]).sum()>=3}
if __name__=="__main__":
    print("agreement with angle.py words-only (looked at last):")
    for n,V in (("EDGES",E),("CHORD",CH)):
        P=[p for p in V if p in OLD]; d=np.array([gap(V[p],OLD[p]) for p in P]); m=cm(d); print(f"  {n}: {len(P)} pages, offset {m:+.1f}, scatter around it: median {np.median(abs(gap(d,m))):.1f}, circular corr {np.corrcoef([gap(V[p],cm(list(V.values()))) for p in P],[gap(OLD[p],cm(list(OLD.values()))) for p in P])[0,1]:.2f}")
    kg=lambda p:not inner(S(p)); ty=lambda p:I[p].get("I","?")+I[p].get("L","?"); hl=lambda p:I.get(p,{}).get("H")
    cov=[lambda p:R[p]["dk"],lambda p:np.log(R[p]["width"]),lambda p:R[p]["tilt"],*[lambda p,i=i:R[p]["mix"][i] for i in (0,1,2)]]
    print("\nCLAIM A")
    lineA("old ruler",OLD); lineA("EDGES",E)
    for n,V in (("EDGES before line tilt",{p:x+R[p]["tilt"] for p,x in E.items()}),("EDGES no middle sheets",{p:x for p,x in E.items() if p in I and I[p].get("B") and kg(p)}),("EDGES plain pages only (no foldouts)",{p:x for p,x in E.items() if re.match(r"f\d+[rv]$",p)}),*[(f"EDGES strength>={c}",{p:x["edge"] for p,x in R.items() if x["edge_s"]>=c}) for c in (0,.15,.4,.5,.6)],*[(f"EDGES label {h}",{p:x for p,x in E.items() if hl(p)==h}) for h in "123"],("EDGES fronts",{p:x for p,x in E.items() if "r" in p}),("EDGES backs",{p:x for p,x in E.items() if "v" in p}),("EDGES equal letter mix",classes("ec")),("EDGES minus darkness,width,tilt,letters",res(E,cov)[0])): lineA(n,V)
    lineA("EDGES within picture type + language too",E,extra=ty); lineA("upright/level width, equal words",upl(),False); lineA("CHORD",CH); lineA("CHORD strength>=.06",{p:x["chord"] for p,x in R.items() if x["chord_s"]>=.06}); lineA("ink darkness",{p:x["dk"] for p,x in R.items()},False); lineA("stroke width (log)",{p:np.log(x["width"]) for p,x in R.items()},False); lineA("letter mix (share of i words)",{p:x["mix"][0] for p,x in R.items()},False)
    print("  share of page scatter explained by darkness,width,tilt,letters: %.2f"%res(E,cov)[1])
    # leave one quire / sheet out
    q=[]; 
    for Q in sorted({I[p]["Q"] for p in E if p in I and I[p].get("Q")}):
        L=leaves({p:x for p,x in E.items() if p in I and I[p].get("Q")!=Q}); T=A(L); v=np.array(list(L.values())); q.append((T.pub(T.d(v),T.same),Q))
    print("  leave one quire out, gap from %.1f (without %s) to %.1f (without %s)"%(*min(q),*max(q)))
    print("\nCLAIM B (p = share of random pairings with total at least as small)")
    pc=[(f"old ruler contrast>={c}",{p:F[p]["text"][0] for p in F if F[p].get("text") and F[p]["text"][1]>=c}) for c in (1.0,1.25,1.4,1.5,1.6,1.7)]; pe=[(f"EDGES strength>={c}",{p:x["edge"] for p,x in R.items() if x["edge_s"]>=c}) for c in (0,.15,.26,.4,.5,.6)]
    for n,V in pc+pe: lineB(n,V)
    lineB("EDGES no middle sheets",E,keep=kg); lineB("old no middle sheets",OLD,keep=kg); lineB("EDGES before line tilt",{p:x+R[p]["tilt"] for p,x in E.items()}); lineB("EDGES equal letter mix",classes("ec")); lineB("EDGES minus darkness,width,tilt,letters",res(E,cov)[0])
    for h in "123": lineB("EDGES label "+h,E,keep=lambda p:I[p]["H"]==h)
    lineB("upright/level width x100",upl(),False); lineB("CHORD",CH); lineB("CHORD strength>=.06",{p:x["chord"] for p,x in R.items() if x["chord_s"]>=.06})
    print("  same pages for both rulers:"); P=set(E)&set(OLD); lineB("   old",{p:OLD[p] for p in P}); lineB("   EDGES",{p:E[p] for p in P})
    for n,V in (("old",OLD),("EDGES",E)):
        k,M=mat(build(V)); o=[]
        for i in range(len(k)): b=B(np.delete(M,i,0),r,20000,boot=False); D=pairs(np.delete(M,i,0)); o.append((b["p"],k[i],np.nanmean(D[:,1:])-np.nanmean(D[:,0])))
        o.sort(); print(f"  {n}: leave one sheet out, p from {o[0][0]:.4f} (without {o[0][1]}) to {o[-1][0]:.4f} (without {o[-1][1]}); {sum(x[0]>.05 for x in o)} of {len(o)} above .05; gap {min(x[2] for x in o):+.2f} to {max(x[2] for x in o):+.2f}")
        D=pairs(M).sum(-1); ok=np.isfinite(D).all(1); g=D[ok]; w=g[:,1:].mean(1)-g[:,0]; j=np.argsort(-w); kk=[x for x,y in zip(k,ok) if y]; print("     biggest contributors:",[(kk[i][:2],round(float(w[i]),1)) for i in j[:4]],"; without top 2 p %.3f"%B(np.delete(M[ok],j[:2],0),r,20000,boot=False)["p"], "; sign: %d of %d sheets favour same face"%((w>0).sum(),len(w)))
