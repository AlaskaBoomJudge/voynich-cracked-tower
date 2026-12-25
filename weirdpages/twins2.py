import glob,os; from twins import *; from compare_src import books
P,_=load("ZL"); rng=np.random.default_rng(8)
def once(P,scale=8):
    G=[group(n) for n,_ in P]; o=[None]*len(P)
    for g in set(G):
        I=[i for i in range(len(P)) if G[i]==g]; L=[(a+rng.normal()*scale,l) for a,i in enumerate(I) for l in P[i][1]]; L=[l for _,l in sorted(L,key=lambda x:x[0])]; k=0
        for i in I: n=len(P[i][1]); o[i]=(P[i][0],L[k:k+n]); k+=n
    return o
m=[]
for t in range(40): I,J,s,*_=pairs(Book(once(P))); m.append(np.sort(s)[-5:][::-1])
m=np.array(m); print("each line used once, 40 books: highest pair",np.quantile(m[:,0],[0,.5,.95,1]).round(2),"fifth pair median",np.median(m[:,4]).round(2))
for n,D in books(P): I,J,s,*_=pairs(Book(D,[p[0] for p in P])); print("book",n[:40],np.sort(s)[-5:][::-1].round(2))
I,J,s,*_=pairs(Book(P)); print("Voynich",np.sort(s)[-6:][::-1].round(2))
