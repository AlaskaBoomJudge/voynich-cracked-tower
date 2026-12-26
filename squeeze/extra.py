"""Added after seeing the main numbers: same next sign for the eye scores; doubtful spaces; the second reading (IT2a)."""
from groups import *
from collections import defaultdict
C,E=pickle.load(open("squeeze/checked.pkl","rb")); rng=np.random.default_rng(6)
def boot(f,V,n=2000):
    by=defaultdict(list); [by[d["p"]].append(d) for d in V]; pp=list(by.values()); return np.nanpercentile([f([d for i in rng.integers(0,len(pp),len(pp)) for d in pp[i]]) for _ in range(n)],[2.5,97.5]).round(2)
def m(V):
    s=w=0
    for k in("kt","d","other"):
        c=lambda d:"kt" if d["nx"] in "ktpfKTPF" else "d" if d["nx"]=="d" else "other"
        a=[d["e"]>0 for d in V if d["grp"]=="a" and c(d)==k]; b=[d["e"]>0 for d in V if d["grp"]=="d" and c(d)==k]
        if a and b: n=len(a)*len(b)/(len(a)+len(b)); s+=n*(np.mean(a)-np.mean(b)); w+=n
    return s/w
print("eye, not tight, a minus d, same kind of next sign:",round(m(E),2),boot(m,E))
IT={(p,l):words(t) for p,v in loci("replication/IT2a-n.txt").items() for l,t in v}
def itcut(d):
    W=IT.get((d["p"],d["loc"]))
    if not W: return None
    s="".join(x[0] for x in W); k=set(np.cumsum([len(x[0]) for x in W])[:-1]); t=A[d["li"]]["w"]; j=d["j"]
    import difflib
    for a,b,n in difflib.SequenceMatcher(None,t,s,autojunk=False).get_matching_blocks():
        if a<=j and j+1<a+n: return (j-a+b+1) in k
    return None
A,P=load()
for g in("a","d","c","b"):
    v=[(d["g"],itcut(d)) for d in C if d["grp"]==g]; print(g,"IT2a has a space:",sum(x is True for _,x in v),"no space:",sum(x is False for _,x in v),"unclear",sum(x is None for _,x in v),"mean gap",[round(np.mean([a for a,x in v if x is t]),2) if any(x is t for _,x in v) else None for t in(True,False)])
f=[d for d in P if d["grp"]=="f" and d["c"] in "yn" and d["q"]>0]
for n,v in(("doubtful spaces after y/n, middle",[d["g"] for d in f if d["q"]<d["n"]-2]),("doubtful, last",[d["g"] for d in f if d["q"]==d["n"]-2])): print(n,len(v),"median",round(np.median(v),2),"mean",round(np.mean(v),2),"10-90%",np.percentile(v,[10,90]).round(2))
print("pages with checked a",len({d["p"] for d in C if d["grp"]=="a"}),"sheets",len({(meta[d["p"]].get("Q"),meta[d["p"]].get("B")) for d in C if d["grp"]=="a"}))
pa=defaultdict(lambda:defaultdict(list)); [pa[d["p"]][d["grp"]].append(d["g"]) for d in C]; x=[np.mean(v["a"])-np.mean(v["d"]) for v in pa.values() if v["a"] and v["d"]]; y=[np.mean(v["a"])-np.mean(v["c"]) for v in pa.values() if v["a"] and v["c"]]; print("same page: a minus d",len(x),round(np.mean(x),3),"a below d on",sum(z<0 for z in x),"; a minus c",len(y),round(np.mean(y),2),"a below c on",sum(z<0 for z in y)); q=[np.mean(v["a"]) for v in pa.values() if v["a"]]; print("page means of a",np.percentile(q,[0,10,50,90,100]).round(2))
