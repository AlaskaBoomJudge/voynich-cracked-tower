from core import *
P,_=load("ZL"); rng=np.random.default_rng(50); size=np.array([sum(len(l[0]) for l in x) for _,x in P]); TB=Counter()
for b in range(3):
    D,T=plant(drift(P,rng),rng,.7); B=Book(D); M,sg,par=final(B.score("peers",60,b)); S=tot(M)
    print({k:np.round(v,4).tolist() for k,v in par.items()})
    for i in np.argsort(-S)[:14]: TB[B.G[i]]+=1; print(B.G[i],size[i],round(S[i],2),M[i].round(1),"PLANT" if i in T else "")
    print("plants"); [print(B.G[i],size[i],round(S[i],2),M[i].round(1)) for i in T]
    g=np.array(B.G); print({x:(sum(g==x),S[g==x].mean().round(2)) for x in sorted(set(g))})
