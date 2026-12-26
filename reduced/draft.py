import json,random,numpy as np
from collections import Counter
j=json.load(open("tinyai/zl.json",encoding="utf8")); LN=[l for _,L in j["PG"] for l,_,_ in L]; C=Counter(c for l in LN for w in l for c in w); big=[c for c,n in C.items() if n>=80 and c!="?"]
R={"usual":{}, "R1 twins":dict(S="C",t="k",f="p",T="K",F="P",g="m")}; R["R2 + p is a fancy k"]={**R["R1 twins"],"p":"k","f":"k","P":"K","F":"K"}; R["R3 + r is l"]={**R["R2 + p is a fancy k"],"r":"l"}
def st(m):
    X=[["".join(m.get(c,c) for c in w) for w in l] for l in LN]; W=Counter(w for l in X for w in l); n=sum(W.values()); s=Counter(c for w in W for c in w for _ in range(W[w]))
    g=lambda k:sum(v-1 for v in Counter(tuple(l[i:i+k]) for l in X for i in range(len(l)-k+1)).values() if v>1); big2=Counter(x for l in X for x in zip(l,l[1:])); a=Counter(); b=Counter()
    for (x,y),v in big2.items(): a[x]+=v; b[y]+=v
    return np.array([sum(v>=80 for c,v in s.items() if c!="?"),len(W),sum(v==1 for v in W.values()),g(3)])
twins=[("S","C"),("t","k"),("f","p"),("T","K"),("P","K"),("p","k"),("r","l"),("g","m")]; bad={frozenset(x) for x in twins}|{frozenset(x) for x in(("p","t"),("f","k"),("f","t"),("P","T"),("P","p"),("P","f"))}; rng=random.Random(4)
def rnd(m):   # same number of merges, each folded sign swapped for one with a similar count
    for _ in range(9999):
        q={}
        for a in m:
            if a not in big: continue
            c=[x for x in big if .5<=C[x]/C[a]<=2 and x not in q]; 
            if not c: break
            x=rng.choice(c); y=rng.choice([z for z in big if z!=x and z not in q and frozenset((x,z)) not in bad and C[z]>=.4*C[x]] or [None]); 
            if y is None or x in q.values(): break
            q[x]=y
        else: return q
print("signs, different words, words used once, repeated 3-word runs"); 
for k,m in R.items():
    v=st(m); print(f"{k:22s}",v)
    if m:
        Z=np.array([st(q) for q in (rnd(m) for _ in range(60)) if q]); print("   random merges      ",len(Z),Z.mean(0).round().astype(int)," 5-95%",np.quantile(Z,[.05,.95],axis=0).round().astype(int).tolist())
UN={"C":"ch","S":"sh","T":"cth","K":"ckh","P":"cph","F":"cfh"}
for i in(0,1,2):
    l=dict((n,L) for n,L in j["PG"])["f103r"][i][0]
    for k in("usual","R1 twins","R2 + p is a fancy k"): print(k[:6],"|"," ".join("".join(UN.get(R[k].get(c,c),R[k].get(c,c)) for c in w) for w in l))
