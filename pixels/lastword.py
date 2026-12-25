from dig import *
g=lambda j:[[l[0][j] if j<0 else l[0][len(l[0])//2] for p in sel(h) for l in p[1] if len(l[0])>=5 and not l[1]] for h in "123"]
for n,j in(("last word",-1),("middle word",5)):
    for h,W in zip("123",g(j)):
        N=len(W); print(f"scribe {h} {n:12s} length {np.mean([len(w) for w in W]):.2f} | 3 signs or fewer {100*np.mean([len(w)<=3 for w in W]):.0f}% | ends m {100*np.mean([w[-1]=='m' for w in W]):.1f}% | ee or e inside {100*np.mean(['e' in w[1:-1] for w in W]):.0f}% | bench inside {100*np.mean([any(s in w[1:] for s in 'CS') for w in W]):.0f}% | ends y {100*np.mean([w[-1]=='y' for w in W]):.0f}% | commonest {[(a,round(100*b/N,1)) for a,b in Counter(W).most_common(7)]}")
