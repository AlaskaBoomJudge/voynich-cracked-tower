"""Does the shrinking of the last spaces give enough missed spaces? And are the last spaces before short words tighter?"""
from groups import *
A,P=load(); rng=np.random.default_rng(3); ok={}
NOTE="A place is used if the found word starts lie within one sign of SOME old rectangle start (not: same number of words, which would drop exactly the words that another reader split)."
for li,o in enumerate(A):
    k=np.cumsum([0]+[len(x[0]) for x in o["W"]]); bx=np.array(o["bx"]); ok[li]=[np.abs(bx-o["st"][k[i]]).min()<U for i in range(len(o["W"]))]+[abs(o["en"][-1]-o["bx2"][-1])<U]
J=[d for d in P if d["li"] in ok and ok[d["li"]][d["q"]] and ok[d["li"]][d["q"]+1] and d["c"] in "yn" and d["n"]>=4 and d["q"]>0 and (d["cut"] and d["grp"]!="draw" or d["grp"] in("a","d"))]
for d in J: d["last"]=(d["q"]==d["n"]-2) if d["cut"] else (d["q"]==d["n"]-1); d["joined"]=not d["cut"]
print("places",len(J),"pages",len({d["p"] for d in J}),"lines",len({d["li"] for d in J}),Counter((d["last"],d["joined"]) for d in J))
ed=np.array([0,.1,.2,.3,.4,.5,.6,.8,9]); ix=lambda g:np.clip(np.searchsorted(ed,g,side="right")-1,0,7)
def go(J):
    M=[d for d in J if not d["last"]]; Z=[d for d in J if d["last"]]; gm=np.array([d["g"] for d in M]); jm=np.array([d["joined"] for d in M]); gz=np.array([d["g"] for d in Z]); jz=np.array([d["joined"] for d in Z])
    t=np.array([jm[ix(gm)==k].mean() if (ix(gm)==k).any() else 0 for k in range(8)]); t=np.minimum.accumulate(np.r_[t[:3].max(),t[1:]]) # chance of joining at each gap size
    S=gm[~jm]; Sz=gz[~jz]; out=[jm.mean(),jz.mean()]
    # shrink so that the written ones match the last written ones on average: by a fixed amount, or by a factor
    for way in("shift","factor","stretch"):
        f={"shift":np.maximum(S-(S.mean()-Sz.mean()),0),"factor":S*Sz.mean()/S.mean(),"stretch":np.maximum((S-S.mean())*Sz.std()/S.std()+Sz.mean(),0)}[way]
        out.append(jm.mean()+(t[ix(f)].mean()-t[ix(S)].mean()))
    # upper bound: every narrow place mid-line treated as a space the readers may miss
    return out+list(t)
r=go(J); by=defaultdict(list); [by[d["p"]].append(d) for d in J]; pp=list(by.values()); B=np.array([go([d for i in rng.integers(0,len(pp),len(pp)) for d in pp[i]]) for _ in range(1000)]); q=np.nanpercentile(B,[2.5,97.5],axis=0)
for i,n in enumerate(("joined mid-line","joined at the end, seen","expected from shrinking: fixed amount","by a factor","mean and spread matched")): print(f"{n:42s} {100*r[i]:.2f}% [{100*q[0,i]:.2f} {100*q[1,i]:.2f}]")
for i in(2,3,4): e=(B[:,i]-B[:,0])/(B[:,1]-B[:,0]); print("  part of the excess explained",round((r[i]-r[0])/(r[1]-r[0]),2),np.nanpercentile(e,[2.5,97.5]).round(2))
print("text-wide shares in the same lines without any placing filter:",{l:round(100*np.mean([d["grp"] in("a","d") for d in P if d["c"] in "yn" and d["n"]>=4 and d["q"]>0 and (d["cut"] and d["grp"]!="draw" and (d["q"]==d["n"]-2)==l or d["grp"]==("a" if l else "d"))]),2) for l in(False,True)})
print("chance of joining by gap",dict(zip(ed[:-1],np.round(r[5:],2))))
print("gap sizes, share of places: bins",ed[:-1]); 
for l in(0,1):
    for j in(1,0): g=[d["g"] for d in J if d["last"]==l and d["joined"]==j]; print("   last" if l else "   middle","joined" if j else "space ",len(g),np.bincount(ix(g),minlength=8))
# last space by length of the final word, and the same mid-line
print("space before a word of 1,2,3,4,5+ signs (all left signs): mean gap, n, share doubtful")
SP=[d for d in P if d["cut"] and d["grp"]!="draw" and d["li"] in ok and ok[d["li"]][d["q"]] and ok[d["li"]][d["q"]+1] and d["n"]>=4 and d["q"]>0]
for lab,f in(("middle",lambda d:d["q"]<d["n"]-3),("last",lambda d:d["q"]==d["n"]-2)):
    o=[]
    for k in range(1,6): v=[d for d in SP if f(d) and min(len(A[d["li"]]["W"][d["q"]+1][0]),5)==k]; o.append((round(np.mean([d["g"] for d in v]),2),len(v),round(np.mean([d["grp"]=="f" for d in v]),2)))
    print("  ",lab,o)
