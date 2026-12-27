"""Are the published tests fair? (1) my fast copies give the published numbers; (2) made-up page values on the real page layout: no sheet effect -> false alarms; planted effects -> power."""
import sys; sys.path[:0]=["human/attack_sheet_ruler"]
from tests import *
F=json.load(open("human/attack_pen_ruler/main.json")); V={p:F[p]["text"][0] for p in F if F[p].get("text") and F[p]["text"][1]>=1.25}; r=np.random.default_rng(5)
L=leaves(V); ks=list(L); T=A(ks); v=np.array([L[k] for k in ks]); sh=T.shuf(4000,r); d=T.d(v); print("published A again: same %.2f (%d) other %.2f p %.4f"%(d[T.same].mean(),T.same.sum(),d[~T.same].mean(),T.p(v,sh)[1])); o,p=T.p(v,sh,"fair"); print(f"inside-quire weighting: gap {o:+.2f} p {p:.4f}; groups {len(T.G)}, leaves per group {sorted(map(len,T.G))}")
z=T.boot(v,2000,r); f=lambda q:"[%.1f, %.1f]"%tuple(np.percentile(q,[2.5,97.5])); print("redrawn sheets: same",f(z[0]),"other",f(z[1]),"gap",f(z[2]))
ksB,M=mat(build(V)); b=B(M,r,5000); print("published B again:",{k:np.round(q,3).tolist() if hasattr(q,'tolist') else q for k,q in b.items()})
pg=[p for p in V if p in I and I[p].get("B") and I[p].get("H")]; sh=T.shuf(299,r); has=np.isfinite(M); N=600; order={p:i for i,p in enumerate(sorted(pg,key=lambda p:(fo(p),p[len(str(fo(p)))+1:])))}
shB={k:i for i,k in enumerate(ksB)}
def sim(page=6,leaf=0,sheet=0,face=0,front=0,walk=0,shsame=0,resid=0,photo=0):
    e=defaultdict(lambda:None); w=np.cumsum(r.normal(0,walk,len(pg)+1)); n={}
    E=lambda k,s:e.setdefault(k,r.normal(0,s)) if s else 0
    fr=front
    for p in pg:
        s=S(p); m=sorted(mid[s]); fc=(p[len(str(fo(p)))+1:len(str(fo(p)))+2]=="r")==(fo(p)==m[0]); side=p[len(str(fo(p)))+1]; sc=np.exp(E(("h",s),resid)) if resid else 1
        n[p]=sc*r.normal(0,page)+E((fo(p),"l"),leaf)+E((s,"s"),sheet)+E((s,fc,"f"),face)+E((s,side,"x"),photo)+(fr if side=="r" else 0)+w[order[p]]
    return n
C={"no sheet effect, page scatter 6":dict(),"same, page scatter 10":dict(page=10),"leaf effect only (6), page 4":dict(page=4,leaf=6),"slow drift through the book (2 per page)":dict(page=4,walk=2),"stronger drift (4 per page)":dict(page=4,walk=4),"fronts 5 steeper than backs":dict(page=5,front=5),"scatter differs a lot between sheets":dict(page=5,resid=.6),"SHEET 3 (page 4)":dict(page=4,sheet=3),"SHEET 6 (page 4)":dict(page=4,sheet=6),"sheet 6 + leaf 3":dict(page=4,sheet=6,leaf=3),"sheet 6, scatter differs between sheets":dict(page=4,sheet=6,resid=.6),"sheet 6, front/back differ by sheet 3":dict(page=4,sheet=6,photo=3),"SHEET 6 + FACE 2":dict(page=4,sheet=6,face=2),"SHEET 6 + FACE 4":dict(page=4,sheet=6,face=4)}
print(f"\n{N} made-up books each; share of books with p<.05 / p<.01"); print(f"{'':45s}A published     A in-quire      B published test   B range (all others-face) above 0")
for n,k in C.items():
    a=[];a2=[];b=[];c=[]
    for t in range(N):
        n1={p:x+40 for p,x in sim(**k).items()}; l=leaves(n1); x=np.array([l[q] for q in ks]); a.append(T.p(x,sh)[1]); a2.append(T.p(x,sh,"fair")[1]); q=B(mat(build(n1))[1],r,400); b.append(q["p"]); c.append(q["dO"][0]>0)
    g=lambda z:f"{np.mean(np.array(z)<.05):.3f} / {np.mean(np.array(z)<.0101):.3f}"; print(f"{n:45s}{g(a):16s}{g(a2):16s}{g(b):19s}{np.mean(c):.3f}",flush=True)
print("\nA alone, by group size, no sheet effect: share p<.05")
for sz in (2,3,4,5,6):
    kk=[((str(g),str(s)),2*s+j,"1") for g in range(10//sz+1) for s in range(sz) for j in (0,1)]; t=A(kk); q=t.shuf(199,r); print(f"   {sz} sheets a quire, {10//sz+1} quires: {np.mean([t.p(r.normal(0,6,len(kk)),q)[1]<=.05 for _ in range(1500)]):.3f}")
