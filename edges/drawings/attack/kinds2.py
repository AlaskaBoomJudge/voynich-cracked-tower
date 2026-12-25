"""Third kind? Own counts, later lines, scribe 1. For each look: share at drawings against the HIGHEST share any of the comparison groups has.
Groups: mid-line same pages weighted by page and place, line edges, paragraph ends (before), top-line words. Best mix by EM over all groups."""
from odds import *
import sys
LT=lambda w:"+y" if end(w)!=w else "m/g" if w[-1] in "mg" else w[-1] if w[-1] in "ynrlosd" else "?"
def RT(w):
    c=strip(w);a=w[:len(w)-len(c)];return a+"|"+("tall" if c[0] in "ktpf" else "bench" if c[0] in "CSKTPF" else c[0])
for src in SRC:
  for sc in("1","2"):
    R=rows(src,sc);ok=lambda w:w and not bad.search(w)
    for side in("before","after"):
        f=LT if side=="before" else RT; G=defaultdict(list)
        pgs={r[0] for r in R if "|" in r[4] and not r[2]}
        for i,(pg,sh,top,w,s) in enumerate(R):
            if pg not in pgs: continue
            nxt=i+1<len(R) and R[i+1][0]==pg and not R[i+1][2]
            if not top:
                for j,x in enumerate(s):
                    k=j if side=="before" else j+1
                    if ok(w[k]): G["draw" if x=="|" else "mid"].append((f(w[k]),sh,pg))
            e=w[-1] if side=="before" else w[0]
            if ok(e): G["edge" if not top and(side=="after" or nxt) else "parend" if side=="before" and not nxt else "topedge"].append((f(e),sh,pg))
        ks=sorted({x[0] for v in G.values() for x in v}); c=Counter(x[2] for x in G["draw"]); m=Counter(x[2] for x in G["mid"])
        D={g:np.array([sum((c[x[2]]/m[x[2]] if g=="mid" else 1) for x in v if x[0]==k) for k in ks]) for g,v in G.items()}
        src_=[g for g in D if g!="draw"]; Pm=np.array([(D[g]+.3)/(D[g]+.3).sum() for g in src_]); n=D["draw"]; w=np.ones(len(src_))/len(src_)
        for _ in range(3000): z=w[:,None]*Pm; z/=z.sum(0); w=(z*n).sum(1)/n.sum()
        q=w@Pm; dev=2*np.where(n>0,n*np.log(np.maximum(n,1e-9)/n.sum()/q),0).sum()
        # chance with sheets as units: draw whole-sheet weights of residual
        r=np.random.default_rng(0); N=[2*(lambda u:np.where(u>0,u*np.log(np.maximum(u,1e-9)/u.sum()/q),0).sum())(r.multinomial(int(n.sum()),q)) for _ in range(500)]
        print(f"{src} {sc} {side}: n={int(n.sum())} on {len({x[1] for x in G['draw']})} sheets, best mix "+", ".join(f"{g} {a:.2f}" for g,a in zip(src_,w))+f"; misfit {dev:.0f} against chance {np.mean(N):.0f} (max {max(N):.0f})")
        for j in np.argsort(-np.abs(n/n.sum()-q))[:6]: print(f"    {ks[j]:9s} drawings {n[j]/n.sum():.3f} best mix {q[j]:.3f}  "+" ".join(f"{g} {Pm[i,j]:.3f}" for i,g in enumerate(src_)))
