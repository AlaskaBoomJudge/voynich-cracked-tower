from twinnull_f import *
from practice import BOOK
G=grp("1H"); s=np.array(G.sheets); q=np.array([p["q"] for p in G.P])
NA,NB=G.NA.astype(float),np.maximum(G.NB,1).astype(float); al=[]
for b in BOOK+["recut/texts/selfcopy_1.txt","recut/texts/selfcopy_2.txt","recut/texts/naibbe.txt"]+[f"recut/texts/seam_ZL_1_{i}.txt" for i in range(1,7)]:
    W=words(b); o=[]
    for i in range(12):
        CA,CB,Z=pour(G,W,seed((b,i))); f=lambda C:C@Z/np.maximum(C.sum(1),1)[:,None]; A,B=f(CA),f(CB); S=(( A-A.mean(0))*(B-B.mean(0))).sum(1).mean(); o.append(tw(A,B,NA,NB,None,s,q))
    al+=o; print(b.split("/")[-1][:30],np.round(o,2).tolist(),flush=True)
al=np.array(al); print("all ordinary texts: at or above 0.60: %.0f%%, 0.68: %.0f%%, median %.2f"%(100*(al>=.6).mean(),100*(al>=.68).mean(),np.median(al)))
