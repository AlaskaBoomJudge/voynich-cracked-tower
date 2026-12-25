"""Calm bathing, wild plants: chain at equal training size, whole sheets held out. Also word counts per section."""
from chain import *
rng=np.random.default_rng(4)
KD=lambda n:{"B":"bathing B2","S":"stars B3"}.get(meta[n]["I"]) or ("plants A1" if (meta[n]["I"],meta[n].get("L"),meta[n].get("H"))==("H","A","1") else "plants B" if (meta[n]["I"],meta[n].get("L"))==("H","B") else "jars A" if meta[n]["I"]=="P" else "other")
import pickle; B,CH,WF,WS=pickle.load(open("tinyai/attack/base.pkl","rb"))
G=defaultdict(list)
for n,s,W in P: G[KD(n)].append((n,s))
for k,v in G.items(): print(k,"pages",len(v),"signs",sum(len(s) for _,s in v),"AI",round(sum(B[n].sum() for n,_ in v)/sum(len(s) for _,s in v),2),"chain2",round(sum(CH[2][n].sum() for n,_ in v)/sum(len(s) for _,s in v),2),"AI bits per word",round(sum(B[n].sum() for n,_ in v)/sum(len(x) for x in [W for m,s,W in P if KD(m)==k]),1))
def cut(X,N):   # whole pages in random order up to N signs
    o=[];t=0
    for i in rng.permutation(len(X)):
        s=X[i][1][:N-t]; o.append(s); t+=len(s)
        if t>=N: break
    return o,t
print("same-kind training only, other sheets, N signs: bits per sign (chain 2)")
for N in(5000,10000,20000,28000):
    r={}
    for k in("bathing B2","stars B3","plants A1","plants B","jars A"):
        v=[];sh=sorted({sheet(n) for n,_ in G[k]},key=str)
        for rep in range(4):
            a=b=0
            for h in sh:
                S,t=cut([x for x in G[k] if sheet(x[0])!=h],N)
                if t<N: a=None; break
                T=fit(S,2)
                for n,s in G[k]:
                    if sheet(n)==h: q=bits(T,s,2); a+=q.sum(); b+=len(q)
            if a is None: break
            v.append(a/b)
        if v: r[k]=(round(np.mean(v),3),round(np.std(v),3))
    print("  ",N,r)
print("mixed training, 28000 signs of each of bathing and plants A1 (nothing else)")
v=defaultdict(list)
for rep in range(4):
    for k in("bathing B2","plants A1"):
        a=b=0
        for h in sorted({sheet(n) for n,_ in G[k]},key=str):
            S=cut([x for x in G["bathing B2"] if sheet(x[0])!=h],28000)[0]+cut([x for x in G["plants A1"] if sheet(x[0])!=h],28000)[0]; T=fit(S,2)
            for n,s in G[k]:
                if sheet(n)==h: q=bits(T,s,2); a+=q.sum(); b+=len(q)
        v[k].append(a/b)
print({k:(np.mean(x).round(3),np.std(x).round(3)) for k,x in v.items()})
# plain counts at equal size: distinct words in 5000 words
for k in("bathing B2","stars B3","plants A1","plants B","jars A"):
    w=[x[2] for n,s,W in P if KD(n)==k for x in W]; print(k,len(w),"distinct words among 2500 random",np.mean([len(set(rng.choice(w,2500,replace=False))) for _ in range(20)]).round(0),"top 10 words share",round(sum(c for _,c in Counter(w).most_common(10))/len(w),2)) if len(w)>=2500 else None
