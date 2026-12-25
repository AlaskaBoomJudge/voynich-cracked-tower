"""Rival accounts judged by the independent score (odds.py), plus accounts the study did not plant. usage: plants.py ZL|IT runs"""
import sys; sys.path.insert(0,"..")
import odds
from practice2 import *
src,K=sys.argv[1],int(sys.argv[2]); sc="2"
R=[x for x in read(src) if x["h"]=="2"];P=pairs(R);C=Chain(P,R,"2");f,y=weights(P,"2")
gl=[p for p in P if p[3]=="g"]; GL=Counter(ltype(p[8]) for p in gl);GR=Counter(rtype(p[9]) for p in gl)
fr=[split(p[9])[0] for p in gl]
def both(r):
    """real unbroken lines, pretend stops picked so that both the word before and the word after look like real drawing neighbours"""
    Q=[x for x in R if "|" not in x["sep"]];c=[(a,i) for a,x in enumerate(Q) for i in range(len(x["w"])-1) if x["w"][i] and x["w"][i+1]]
    co=[code([(min(i,4),min(len(Q[a]["w"])-2-i,4)) for a,i in c]+[(p[5],p[6]) for p in gl]),code([ltype(Q[a]["w"][i]) for a,i in c]+[ltype(p[8]) for p in gl]),code([rtype(Q[a]["w"][i+1]) for a,i in c]+[rtype(p[9]) for p in gl])]
    n=len(c);w=rake(np.arange(n,n+len(gl)),np.arange(n),co);w/=w.sum();m=min(len(gl),int((w>0).sum()));S=[dict(x,sep=list(x["sep"])) for x in Q]
    for j in r.choice(n,m,replace=False,p=w): S[c[j][0]]["sep"][c[j][1]]="|"
    return S
def edit(S,fn):
    O=[]
    for x in S:
        W=list(x["w"])
        for i,z in enumerate(x["sep"]):
            if z=="|" and W[i] and W[i+1]: W[i],W[i+1]=fn(W[i],W[i+1])
        O.append(dict(x,w=W))
    return O
def add(r):
    def g(a,b):
        if endcore(a)==a and a[-1] in "rls" and r.random()<y: a+="y"
        if split(b)[0]=="":
            q=fr[r.integers(len(fr))]
            if q in("o","y","qo") or q=="d" and b[0] in "aCS" or q=="s" and b[0] in "CS": b=q+b
        return a,b
    return g
def swapq(S,r,q):
    """fixed text, but a share q of the first words after a drawing are replaced by another after-drawing word of the page"""
    pool=defaultdict(list)
    for x in S:
        for i,z in enumerate(x["sep"]):
            if z=="|" and x["w"][i+1]: pool[x["page"]].append(x["w"][i+1])
    return edit2(S,pool,r,q)
def edit2(S,pool,r,q):
    O=[]
    for x in S:
        W=list(x["w"])
        for i,z in enumerate(x["sep"]):
            if z=="|" and W[i+1] and r.random()<q: W[i+1]=pool[x["page"]][r.integers(len(pool[x["page"]]))]
        O.append(dict(x,w=W))
    return O
T={"straight, real words":lambda r:sham(R,r,P,sc),"straight, handy after":lambda r:sham(R,r,P,sc,True),"straight, handy both sides":both,
"real words, fronts REPLACED":lambda r:edit(sham(R,r,P,sc),lambda a,b:(paint_end(a,y,r),paint_front(b,f,r))),
"real words, sign ADDED on top":lambda r:edit(sham(R,r,P,sc),add(r)),
"real, half first words swapped":lambda r:swapq(both(r),r,.5),"real, all first words swapped":lambda r:swapq(both(r),r,1),
"table carries, repainted":lambda r:C.make(R,r,"paint",f,y),"table half, repainted":lambda r:C.make(R,r,"half",f,y),"pen (forgets), repainted":lambda r:C.make(R,r,"pen",f,y)}
Pm=odds.pr(odds.rows(src,"2")); obs={}
for m in("raw","off","gaponly"): x=odds.fit(Pm,m); obs[m]=x[1]/x[0]
print(src,"observed",{k:round(float(v),2) for k,v in obs.items()},"| per plant: median (5-95%), runs at or below observed;",K,"runs")
for n,fn in list(T.items())[3:8]:
    A=[]
    for k in range(K):
        Q=odds.pr(odds.conv(fn(np.random.default_rng(5000+k)))); r=[]
        for m in obs: x=odds.fit(Q,m); r.append(x[1]/max(x[0],.05))
        A.append(r)
    A=np.array(A); o=np.array(list(obs.values()))
    mid=((A[:,0]>.5)|(A[:,1]>.5)).mean()
    print(f"{n:31s}"+" | ".join(f"{m} {np.median(A[:,j]):5.2f} ({np.percentile(A[:,j],5):5.2f} to {np.percentile(A[:,j],95):5.2f}) low {int((A[:,j]<=o[j]).sum()):3d}" for j,m in enumerate(obs))+f" | raw,off both<=obs {int((A[:,:2]<=o[:2]).all(1).sum())} | all three<=obs {int((A<=o).all(1).sum())}",flush=True)
