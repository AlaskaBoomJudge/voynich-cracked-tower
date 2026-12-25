from core import *
R=pickle.load(open(sys.argv[1],"rb")); g=collections.defaultdict(list)
for a,K,v,z,c,l,n in R: g[a[0]].append((a[1],a[2],z[0],z[3],v,c,l))
for k,x in g.items():
    G_=[y[3] for y in x if not math.isnan(y[3])]; P=[y[2] for y in x]
    print(f"{k:26s} n{len(x):2d} grp "+" ".join(f"{y[3]:5.1f}" for y in x)+f" | >3 {sum(z>3 for z in G_)} <2 {sum(z<2 for z in G_)} | rep "+" ".join(f"{p:.1f}" for p in P)+f" <2.8: {sum(p<2.8 for p in P)} | both like Voy {sum(y[3]<2 and y[2]<2.8 for y in x)} | var {100*np.mean([y[4] for y in x]):.1f} carry {np.mean([y[5][0] for y in x]):.1f}/{np.mean([y[5][1] for y in x]):.1f} kinds {np.mean([y[6][0] for y in x]):.0f} pg {np.mean([y[6][1] for y in x]):.0f} 1st {np.mean([y[6][2] for y in x]):.2f} last {np.mean([y[6][3] for y in x]):.2f}")
