from base import *
iso=np.load("tinyai/dig/iso.npy"); names=sorted(set(d["n"] for d in D),key=[n for n,_ in PG].index); idx=defaultdict(list)
for r,d in enumerate(D): idx[d["n"]].append(r)
big=[n for n in names if len(idx[n])>=40]
def itdiff(n):
    I=dict(IT.get(n,[])); a=b=0
    from difflib import SequenceMatcher
    L=defaultdict(list)
    for r in idx[n]: L[D[r]["i"]].append(D[r]["w"])
    for i,ws in L.items():
        x="".join(ws); y_="".join(w for w,*_ in words(I.get(locof[n,i],"")))
        if y_: m=SequenceMatcher(None,x,y_,autojunk=False).get_matching_blocks(); a+=len(x)-sum(k.size for k in m); b+=len(x)
    return a/max(b,1)
Q={"words on page":lambda n:len(idx[n]),"IT2a differs":itdiff,"doubtful spaces":lambda n:np.mean([D[r]["comma"] for r in idx[n]]),"paragraph-top share":lambda n:np.mean([D[r]["top"] for r in idx[n]]),"line length":lambda n:np.mean([D[r]["nl"] for r in idx[n]]),
 "word length":lambda n:np.mean([len(D[r]["w"]) for r in idx[n]]),"words seen nowhere else":lambda n:np.mean([D[r]["els"]==0 for r in idx[n]]),"share daiin":lambda n:np.mean([D[r]["w"]=="daiin" for r in idx[n]]),"recto":lambda n:float("r" in n),"book order":lambda n:names.index(n)}
A=lambda v:np.array([v[idx[n]].mean() for n in big]); M={"raw":A(y),"dull out":A(r1),"dull+rarity out":A(r2)}
from scipy.stats import spearmanr
for k,f in Q.items(): v=np.array([f(n) for n in big]); print(f"  {k:26s}",{m:round(spearmanr(v,x)[0],2) for m,x in M.items()})
for m,x in M.items():
    o=np.argsort(-x); print(m,"top 15:",[(big[i],round(float(x[i]),2),meta[big[i]]["I"]+str(meta[big[i]].get("L"))+str(meta[big[i]].get("H")),len(idx[big[i]])) for i in o[:15]]); print("     named pages rank of",len(big),{n:int(np.where(np.array(big)[o]==n)[0][0])+1 for n in("f24v","f27v","f87v","f17r","f67r2")})
# do the two sides of a leaf / sheet agree, leftover, within scribe and kind
x=M["dull out"]; g=[(meta[n]["I"],meta[n].get("L"),meta[n].get("H")) for n in big]; res=x.copy()
for k in set(g): q=[i for i,z in enumerate(g) if z==k]; res[q]-=res[q].mean()
rng=np.random.default_rng(1)
def same(res,key):
    ks=[key(n) for n in big]; by=defaultdict(list)
    for i,k in enumerate(ks): by[k].append(i)
    return np.mean([res[i]*res[j_] for v in by.values() for a,i in enumerate(v) for j_ in v[a+1:]])/res.var()
def perm(res):
    r=res.copy()
    for k in set(g): q=[i for i,z in enumerate(g) if z==k]; r[q]=res[q][rng.permutation(len(q))]
    return r
leaf=lambda n:re.match(r"f\d+",n)[0]; 
for lab,key in(("same leaf",leaf),("same sheet",lambda n:str(sheet(n)))):
    a=same(res,key); s=[same(perm(res),key) for _ in range(1000)]; print(lab,"likeness of leftover page surprise",round(a,3),"luck",round(np.mean(s),3),"p",(1+sum(v>=a for v in s))/1001)
# more spread between pages than luck?
B=lambda v:np.var([v[idx[n]].mean() for n in big]); 
for lab,v in(("dull out",r1),("dull+rarity out",r2)): se=np.mean([v[idx[n]].var()/len(idx[n]) for n in big]); print(lab,"page spread",round(B(v),4),"expected from single words",round(se,4))
# which words / signs of the five pages: against same style
SGN=sorted({c for d in D for c in d["w"]})
for n in("f24v","f27v","f87v","f17r","f67r2"):
    L=meta[n].get("L") or "U"; W=[D[r]["w"] for r in idx[n]]; O=[d["w"] for d in D if (d["L"]==L or L=="U") and d["n"]!=n]; a=Counter("".join(W)); b=Counter("".join(O)); na=sum(a.values()); nb=sum(b.values())
    Z=sorted(((a[c]-na*b[c]/nb)/np.sqrt(na*(b[c]+1)/nb),un(c),a[c],round(na*b[c]/nb,1)) for c in SGN); print(n,meta[n],len(W),"words; unknown elsewhere",round(np.mean([D[r]["els"]==0 for r in idx[n]]),2),"same style",round(np.mean([d["els"]==0 for d in D if d["L"]==L]),2),"high",[z[1:] for z in Z[::-1][:5]],"low",[z[1:] for z in Z[:4]],"\n    most surprising:",[(un(D[r]["w"]),round(float(r1[r]),1)) for r in sorted(idx[n],key=lambda r:-r1[r])[:10]])
