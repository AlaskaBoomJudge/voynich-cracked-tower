from challenge2 import *
print("\nhow many common words must go? (cut to 8,900 words, mean of 6)")
for n,W in(("English",en),("German",de),("Italian",it)):
    for k in(10,20,40,60):
        d=drop(W,k); a,b=runs(d,min(N,len(d))); print(f"  {n:8s} top {k:2d} out: {100-100*len(d)/len(W):.0f}% of the words gone, score {a:.0f} ({b:.0f}), n {min(N,len(d))}",flush=True)
C=Counter("".join(w) for _,L in vo for l in L for w in l); s=sum(C.values()); print("  share of the 60 commonest words: Voynich %.0f%%"%(100*sum(c for _,c in C.most_common(60))/s), {n:round(100-100*len(drop(W))/len(W)) for n,W in(("English",en),("German",de),("Italian",it),("Latin",lat))})
for n,W in(("English",en),("German",de),("Italian",it)):
    d=drop(W); q=Counter("".join(w) for w in d[:8900]); print("  ",n,"after the cut, its own 60 commonest cover %.0f%%"%(100*sum(c for _,c in q.most_common(60))/min(8900,len(d))))
