from fair import *
O=pickle.load(open(R3/"judge2_main.pkl","rb")); RU,M=pickle.load(open(R3/"judge1_main.pkl","rb"))
for i in("line","line2_pub","grille","grille_pub"):
    print("\n##",i); G=[O[i,r]["gaps"] for r in ROUNDS]; K=set.intersection(*map(set,G)); z=lambda g,k:(g[k][1]-g[k][0])/max(g[k][2],1e-3)
    best=sorted(K,key=lambda k:-min(abs(z(g,k)) for g in G) if len({z(g,k)>0 for g in G})==1 else 0)[:28]
    for k in best: print(k,"z",[round(float(z(g,k)),1) for g in G],"real/fake %",[f"{g[k][0]**2*100:.1f}/{g[k][1]**2*100:.1f}" if k[0]<5 else f"{g[k][0]:.2f}/{g[k][1]:.2f}" for g in G])
    print("tests of the 34 with mean points below .35:",{x:[round(float(zed(R1[r],{x:np.nanmean([m.get(("Round one",x),np.nan) for m in M[i,r]])},x)),1) for r in ROUNDS] for x in sum(TESTS.values(),[]) if np.mean([np.mean([pts(zed(R1[r],{x:m.get(("Round one",x),np.nan)},x)) for m in M[i,r]]) for r in ROUNDS])<.35})
