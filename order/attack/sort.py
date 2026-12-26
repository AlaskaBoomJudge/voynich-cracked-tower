from core import *
R={"ZL":groups(),"IT2a":it2a()}; LD={"stars, scribe 3":["105|114 104|115 106|113 107|112 108|111 103|116"],"bathing, scribe 2":["76|83 77|82 79|80 75|84 78|81","77|82 78|81 75|84 76|83 79|80"]}
rng=np.random.default_rng(0)
for g,T in LD.items():
    for rd in R:
        s=R[rd][g]; ks=list(s); N=[nm(s[k]) for k in ks]; U=[[l for _,p in s[k] for l in p] for k in ks]; tg=[[N.index(x) for x in t.split()] for t in T]; ln=np.array([sum(map(len,u)) for u in U])
        same=lambda p,t:p==t or p==t[::-1]
        print(f"\n== {g} {rd}; words per sheet",dict(zip(N,ln.tolist())))
        SS=sims(U); ps={k:best(S) for k,S in SS.items()}
        for k,p in ps.items(): print(f"  {k:24s}{' '.join(N[i] for i in p)} | neighbors shared with published {[round(near(p,t),2) for t in tg]} | size against place r {np.corrcoef(ln[p],range(len(p)))[0,1]:+.2f}")
        a=[same(x,y) for x,y in itertools.combinations(ps.values(),2)]; print("  pairs of measures giving the very same order %.2f (chance %.3f)"%(np.mean(a),2/math.factorial(len(N))))
        S=SS["threes"]; 
        P=[(i,j) for i,k in enumerate(ks) for j in range(len(s[k]))]; c=[]
        for i,j in P: V=[[l for b,(_,p) in enumerate(s[k]) for l in p if (a,b)!=(i,j)] for a,k in enumerate(ks)]; c.append([(same(best(matrix(V,"threes")),t),near(best(matrix(V,"threes")),t)) for t in tg])
        c=np.array(c,float); print("  one page left out: exact",c[:,:,0].mean(0).round(2),"neighbors",c[:,:,1].mean(0).round(2),"of",len(P))
        V=[[l for _,p in s[k] for l in p[1:]] for k in ks]; p=best(matrix(V,"threes")); print("  without each page's first line:",' '.join(N[i] for i in p))
        for kd in("threes","words"):
            q=[best(matrix(thin(U,int(ln.min()*.9),rng),kd)) for _ in range(300)]; print(f"  {kd}, every sheet cut to {int(ln.min()*.9)} words, 300 draws: exact",[round(np.mean([same(p,t) for p in q]),2) for t in tg],"neighbors",[round(np.mean([near(p,t) for p in q]),2) for t in tg],"commonest",Counter(tuple(min(p,p[::-1])) for p in q).most_common(1)[0][1]/300)
            L=[l for u in U for l in u]; 
            q=[best(matrix([[u[i] for i in rng.integers(0,len(u),len(u))] for u in U],kd)) for _ in range(300)]; print(f"  {kd}, lines redrawn: exact",[round(np.mean([same(p,t) for p in q]),2) for t in tg],"neighbors",[round(np.mean([near(p,t) for p in q]),2) for t in tg])
