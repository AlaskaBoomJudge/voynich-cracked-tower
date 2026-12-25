from dig import *
def clean(P,c):
    k=lambda j,n,top:(("L",j) if j<n-j-1 else ("R",n-j-1)) if min(j,n-j-1)<3 else ("M",0)
    S=defaultdict(lambda:[np.zeros(3),0]); G=[]
    for n,L in P:
        mu=np.mean([c[w] for l in L for w in l[0]],0)
        for l in L:
            for j,w in enumerate(l[0]): z=S[k(j,len(l[0]),0)+(l[1],)]; z[0]+=np.array(c[w])-mu; z[1]+=1
    for n,L in P:
        w=max(len(l[0]) for l in L); A=np.full((len(L),w,3),np.nan)
        for r,l in enumerate(L):
            for j,x in enumerate(l[0]): z=S[k(j,len(l[0]),0)+(l[1],)]; A[r,j]=np.array(c[x])-z[0]/z[1]
        G.append((A-np.nanmean(A,(0,1)))/60)
    return G
from collections import defaultdict
for h in "123":
    r,z=offs(clean(sel(h),cv),K=40); print("scribe",h,"directly below, lines +1..+6:",(100*r[1:,6]).round(1),"| 1-3 words to the side:",(100*r[1:,[3,4,5,7,8,9]].mean(1)).round(1),"z below",z[1:,6].round(1))
