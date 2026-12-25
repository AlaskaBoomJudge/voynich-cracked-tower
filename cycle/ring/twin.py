from voynich import *
r=np.random.default_rng(0)
for w in SRC:
    G=Group(w,"1A"); q=[p["q"] for p in G.P]; kd=[p["kind"] for p in G.P]; print(w,Counter(kd))
    print(" as is",geometry(G,G.CA,G.CB,G.Z,G.sheets,q,r,None)["twin"]," picture kind removed",geometry(G,G.CA,G.CB,G.Z,G.sheets,q,r,kd)["twin"])
    I=np.array([k=="H" for k in kd]); print(" plant pages only",geometry(G,G.CA[I],G.CB[I],G.Z,[s for s,i in zip(G.sheets,I) if i],[s for s,i in zip(q,I) if i],r,None)["twin"])
    y,V,m=prep(G.CA,G.CB,G.Z,6); a=(G.CA@G.Z/np.maximum(G.CA.sum(1),1)[:,None]-m)@V; b=(G.CB@G.Z/np.maximum(G.CB.sum(1),1)[:,None]-m)@V; c=(a*b).sum(1); o=np.argsort(-c); print(" share of all page difference carried by the 10 most unusual pages %.0f%%"%(100*c[o[:10]].sum()/c.sum()),[G.P[i]["name"] for i in o[:10]])
    f=[0,0]
    for i in range(G.n):
        J=np.array([j for j in range(G.n) if q[j]!=q[i]]); j=J[((a[J]-a[i])**2).sum(1).argmin()]; f[0]+=kd[j]==kd[i]; f[1]+=np.mean([kd[x]==kd[i] for x in J])
    print(" twin has the same picture kind: %.0f%%, by chance %.0f%%"%(100*f[0]/G.n,100*f[1]/G.n))
