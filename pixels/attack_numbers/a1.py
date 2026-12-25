# Part 1: their own code, checked: wrong neighbours, fakes for the 2+3 subset, pair counts
import sys; sys.path.insert(0,"pixels")
import cliff as K
from cliff2 import *
full=[m for m in meta]; FI={n:i for i,n in enumerate(full)}
def sel23(P,s): return [p for p in P if meta[p[0]].get("H","") in tuple(s)]
def score2(C,names,adj):
    # same formula, but over-the-turn pairs need pages really next to each other when adj
    n=len(C); X=np.array([z[5] for z in C]); g=np.array([z[1] for z in C]); w=np.array([z[6] for z in C],float)
    for a in set(g): m=g==a; X[m]-=(X[m]*w[m,None]).sum(0)/w[m].sum()
    X/=60; r=[]
    for a in range(n):
        for b in range(a+1,min(n,a+16)):
            if C[b][0]>C[a][0]+1 or g[a]!=g[b]: break
            same=C[a][0]==C[b][0]; real=FI[names[C[b][0]]]-FI[names[C[a][0]]]==1
            if not same and adj and not real: continue
            r.append((b-a,same,real,(X[a]*X[b]).mean(),names[C[a][0]],names[C[b][0]],C[a][4]==C[b][4]))
    q=lambda s,k:np.mean([z[3] for z in r if z[1]==s and z[0]==k])
    S=[q(True,k) for k in(1,2,3)];D=[q(False,k) for k in(1,2,3)]
    return np.array([np.mean(S),np.mean(D),1-np.mean(D)/np.mean(S)]),r
for n,s in(("all","12345"),("1","1"),("2+3","23"),("2","2"),("3","3")):
    Q=sel23(P,s); C=chunks(Q,c=f6); nm=[p[0] for p in Q]
    a,r=score2(C,nm,False); b,_=score2(C,nm,True)
    bad={(z[4],z[5]) for z in r if not z[1] and not z[2]}
    print(n,"pages",len(Q),"theirs",a.round(3),"true neighbours only",b.round(3),"turn pairs",sum(not z[1] and z[0]<4 for z in r),"false",sum(not z[1] and not z[2] and z[0]<4 for z in r),sorted(bad)[:12],"groups",Counter(z[1] for z in {(c[0],c[1]) for c in C}))
Q=sel23(P,"23")
for k in("page","drift","sheet","paragraph"):
    r=np.array([sc(fake(Q,k)) for _ in range(20)]); print("FAKE 2+3",k,"cliff",np.percentile(r[:,2],[5,50,95]).round(2),"fade",np.percentile(r[:,3],[5,50,95]).round(2),"same",np.median(r[:,0]).round(3),flush=True)
