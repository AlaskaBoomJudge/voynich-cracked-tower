"""Is the book exam fair? Compare how concentrated the bodies are and how far fondness spreads; then redo the book exam without words commoner than the Voynich's commonest o-body. No Voynich score."""
from a import *
o=[lib.split1(x)[1] for x in w0 if x]; o=[x for x in o if x[0]=="o"]; c=Counter(o); T=sum(c.values()); cap=max(c.values())
print("Voynich o-bodies: cases",T,"commonest share %.3f"%(cap/T),"effective bodies %.0f"%(T*T/sum(v*v for v in c.values())),"(fondness spread in ZL-like fakes 0.15-0.16, q effect 0.39)")
B,_=books(); K=12
for name in("as published","common words left out"):
    L=np.zeros((len(B),K)); sd=[]; bw=[]; eff=[]; top=[]
    for i,(nm,W,_) in enumerate(B):
        cw=Counter(W)
        if name=="as published": S=letters(W); mk=W
        else:   # flag usable words by a leading mark; words too common are never cases
            # letters chosen again among the words that remain
            U=np.array([x if cw[x]<=cap else "" for x in W],object); cc=Counter(x[0] for x in U if x); S0=set(); t=0
            for k,v in cc.most_common():
                if t<.33*len(W): S0.add(k); t+=v
            mk=np.array([("#"+x) if u and x[0] in S0 else x for x,u in zip(W,U)],object); S={"#"}
        d=Counter(x for x in mk if x[0] in S); s=sum(d.values()); eff.append(s*s/sum(v*v for v in d.values())); top.append(max(d.values())/s)
        for k in range(K):
            P,al=case(mk,S,np.random.default_rng(1000*k+7)); r=lib.score(P,1,0); L[i,k]=r["L"]; sd.append(r["sdf"]); bw.append(r["bw"])
    h=(L>.5).sum(0); print(f"{name}: effective bodies median {np.median(eff):.0f} commonest share {np.median(top):.2f} | spread {np.median(sd):.2f} q effect {np.median(bw):.2f} | L median {np.median(L):+.2f} 5-95% {np.percentile(L,5):+.2f} {np.percentile(L,95):+.2f} wrong {(L>.5).mean():.3f} | per redraw {sorted(h.tolist())} pass {(h<=2).mean():.2f}",flush=True)
    print("   per book wrong",(L>.5).mean(1).round(2).tolist())
