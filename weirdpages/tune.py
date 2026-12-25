from core import *
P,_=load("ZL"); rng=np.random.default_rng(77); size=np.array([sum(len(l[0]) for l in x) for _,x in P]); K=HIST+SCAL
comp=lambda x:np.where(x>2,2+2*np.log(np.maximum(x,2)/2),np.maximum(x,-2)); 
R={"cap6":lambda x:np.clip(x,-2,6),"cap12":lambda x:np.clip(x,-2,12),"log":comp,"nocap":lambda x:np.maximum(x,-2)}
res=defaultdict(list); lc=defaultdict(list)
for frac in(.2,.4,.6):
    for b in range(6):
        D,T=plant(drift(P,rng),rng,frac); B=Book(D); o=B.score("peers",60,b); _,sg,_=final(o); S={k:sg[k] if k in HIST else (abs(sg[k])-.8)/.6 for k in K}
        ok=np.array([g not in("3x","1x") for g in B.G])
        for n,f in R.items():
            M=np.array([np.mean([f(S[k]) for k in FAM[a]],0) for a in FN]).T
            for c,s in(("mean",M.mean(1)),("top4",np.sort(M,1)[:,-4:].mean(1)),("weighted",M@np.array([2,2,1,1,1,1,1])/9)):
                rk=np.argsort(np.argsort(np.where(ok,-s,99))); res[n,c,frac]+=list(rk[T]<10); lc[n,c].append(spear(s,size))
for n in R:
    for c in("mean","top4","weighted"): print(n,c,[round(float(np.mean(res[n,c,f])),2) for f in(.2,.4,.6)],"length",round(float(np.mean(lc[n,c])),2))
