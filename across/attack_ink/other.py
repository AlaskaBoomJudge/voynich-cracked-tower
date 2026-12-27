"""Other sections: leaf arrow, inner sheet join, today's page order. Centered inside picture kind x hand; own measure, 2014 photos."""
import itertools,re,sys,csv,numpy as np; from collections import defaultdict
from stars import words; from lib import I; D=words("half"); g=np.random.default_rng(2)
MINW=int(sys.argv[1]) if len(sys.argv)>1 else 40
def ends(p,m="dark"):
    w=D[p]; y=np.array([r["y"] for r in w]); k=np.array([r[m] for r in w]); a,b=np.quantile(y,[.25,.75]); return np.median(k[y<=a]),np.median(k[y>=b])
P=[p for p in D if p in I and re.fullmatch(r"f\d+[rv]",p) and len(D[p])>=MINW]; lab=lambda p:("3","S") if p=="f115r" else (I[p].get("H"),{"T":"T"}.get(I[p].get("I"),I[p].get("I"))); sheet=lambda p:I[p]["Q"]+I[p].get("B","?"); E={p:ends(p) for p in P}; W={p:ends(p,"width") for p in P}
Z={}
for src,nm in((E,"dark"),(W,"width")):
    G=defaultdict(list); [G[lab(p)+(p[-1],)].append(p) for p in P]
    for k,v in G.items():
        x=np.array([src[p] for p in v]); s=x.std(0) if len(v)>3 else np.full(2,np.nan); [Z.__setitem__((nm,p),(x[i]-x.mean(0))/s) for i,p in enumerate(v)]
def flip(d,grp,n=20000):
    U=sorted(set(grp)); s=np.array([sum(a for a,b in zip(d,grp) if b==u) for u in U]); e=np.array(list(itertools.product((1,-1),repeat=len(U)))) if len(U)<14 else np.sign(g.random((n,len(U)))-.5); return np.mean(abs(e@s)>=abs(s.sum())-1e-9)
KS={"plants, scribe 1":("1","H"),"plants, scribe 2":("2","H"),"plants, scribe 5":("5","H"),"bathing, scribe 2":("2","B"),"stars":("3","S")}
print("pages",len(P),"with at least",MINW,"words")
for m in("dark","width"):
    print("\n",m,"foot of front > top of back | foot of back > top of front | arrow, p by leaf, p by sheet")
    for t,k in [*KS.items(),("all but stars",None)]:
        L=[f"f{n}" for n in range(1,117) if (m,f"f{n}r") in Z and (m,f"f{n}v") in Z and lab(f"f{n}r")==lab(f"f{n}v") and (lab(f"f{n}r")==k if k else lab(f"f{n}r")!=("3","S"))]; L=[l for l in L if np.isfinite(Z[m,l+"r"]).all() and np.isfinite(Z[m,l+"v"]).all()]
        if len(L)<5: print(f"  {t:20s} {len(L)} leaves, too few"); continue
        fw=np.array([Z[m,l+"r"][1]*Z[m,l+"v"][0] for l in L]); bw=np.array([Z[m,l+"v"][1]*Z[m,l+"r"][0] for l in L]); ff=np.mean([Z[m,l+"r"][1]*Z[m,l+"v"][1] for l in L]); tt=np.mean([Z[m,l+"r"][0]*Z[m,l+"v"][0] for l in L]); d=fw-bw; print(f"  {t:20s} n {len(L):2d} {fw.mean():+.2f} | {bw.mean():+.2f} | {d.mean():+.2f} p {flip(d,L):.3f} {flip(d,[sheet(l+'r') for l in L]):.3f} | foot-foot {ff:+.2f} top-top {tt:+.2f}")
    def pairs(L,t):
        L=[(a,b) for a,b in L if (m,a) in Z and (m,b) in Z and lab(a)==lab(b) and np.isfinite(Z[m,a]).all() and np.isfinite(Z[m,b]).all()]
        for u,q in(("stars",[x for x in L if lab(x[0])==("3","S")]),("not stars",[x for x in L if lab(x[0])!=("3","S")])):
            if len(q)<4: print(f"  {t} {u}: {len(q)}, too few"); continue
            f=np.array([Z[m,a][1]*Z[m,b][0] for a,b in q]); r=np.array([Z[m,b][1]*Z[m,a][0] for a,b in q]); A=np.array([Z[m,a][1] for a,b in q]); B=np.array([Z[m,b][0] for a,b in q]); A2=np.array([Z[m,b][1] for a,b in q]); B2=np.array([Z[m,a][0] for a,b in q]); gr=[lab(a) for a,b in q]
            def sh(x,y,n=5000):
                o=(x*y).mean(); c=0
                for _ in range(n):
                    z=y.copy()
                    for h in set(gr): i=[j for j,w in enumerate(gr) if w==h]; z[i]=z[g.permutation(i)]
                    c+=(x*z).mean()>=o-1e-9
                return c/n
            print(f"  {t} {u}: n {len(q)} first foot > second top {f.mean():+.2f} p {sh(A,B):.3f} | second foot > first top {r.mean():+.2f} p {sh(A2,B2):.3f} | difference p {flip(f-r,range(len(q))):.3f}")
    pairs([(f"f{n}v",f"f{n+1}r") for n in range(1,116)],"today: back > next front")
    S=defaultdict(list); [S[sheet(p)].append(int(p[1:-1])) for p in P]; pairs([(f"f{min(v)}v",f"f{max(v)}r") for v in S.values() if min(v)<max(v)],"same sheet: first leaf back > second leaf front")
    pairs([(f"f{max(v)}v",f"f{min(v)}r") for v in S.values() if min(v)<max(v)],"same sheet: second leaf back > first leaf front")
