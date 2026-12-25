import time,pickle; from ai import score; from chain import *
t=time.time(); B={}
for n,s,W in P: B[n]=score(s,f"tinyai/gpu/f{f[n]}_s1.pt")
print("ai secs",time.time()-t)
gap=max(abs(B[n][a:e]-np.array(r[3])).max() for n,s,W in P for (i,j,w,a,e),r in zip(W,R[n])); print("largest gap to surprise.json",gap)
CH={o:{} for o in(1,2,3,4)}; WF={}; WS={}
for k in range(8):
    tr=TRAIN(k); names={n for n,_ in tr}; c=Counter(w for n,s,W in P if n in names for _,_,w,_,_ in W); N=sum(c.values())
    cs={L:Counter(w for n,s,W in P if n in names and meta[n].get("L")==L for _,_,w,_,_ in W) for L in "AB"}
    for o in CH:
        T=fit([s for _,s in tr],o)
        for n,s,_ in P:
            if f[n]==k: CH[o][n]=bits(T,s,o)
    for n,s,W in P:
        if f[n]==k: WF[n]=[c[w] for _,_,w,_,_ in W]; d=cs.get(meta[n].get("L"),c); WS[n]=[d[w] for _,_,w,_,_ in W]
pickle.dump((B,CH,WF,WS),open("tinyai/attack/base.pkl","wb"))
tot=lambda X:sum(v.sum() for v in X.values())/sum(len(v) for v in X.values())
print("bits/sign, ends pooled: AI",tot(B),{o:round(tot(CH[o]),3) for o in CH})
