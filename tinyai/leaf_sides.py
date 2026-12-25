"""Bystroushaak's question: are the two sides of a leaf more alike than facing pages? Sign-pair profiles, same scribe, style and picture kind."""
import json,re,numpy as np
from collections import Counter
j=json.load(open("tinyai/zl.json")); m=j["meta"]
P=[(n,[w for l,_,_ in L for w in l]) for n,L in j["PG"]]; P=[(n,w) for n,w in P if len(w)>=50]
def prof(w,v=None):
    c=Counter(a+b for x in w for a,b in zip("^"+x,x+"$")); return c
C=[prof(w) for _,w in P]; keys=[k for k,_ in sum(C,Counter()).most_common(120)]
X=np.array([[c[k]/sum(c.values()) for k in keys] for c in C]); X=np.sqrt(X)
g=[(m[n].get("H"),m[n].get("L"),m[n].get("I")) for n,_ in P]
Z=X.copy()
for h in set(g):
    i=[a for a,b in enumerate(g) if b==h]; Z[i]-=Z[i].mean(0)
Z/=np.linalg.norm(Z,axis=1,keepdims=True)+1e-9; S=Z@Z.T
nm=[re.match(r"f(\d+)([rv])(\d?)$",n) for n,_ in P]; idx={(int(a[1]),a[2]):i for i,a in enumerate(nm) if a and not a[3]}
sheet=[(m[n].get("Q"),m[n].get("B")) for n,_ in P]; T={"two sides of a leaf":[],"facing pages, different sheets":[],"facing pages, same sheet":[],"next leaf over, same side, different sheets":[],"same sheet, other leaf":[],"same group, far apart":[]}
for i in range(len(P)):
    for k in range(i):
        if g[i]!=g[k] or not nm[i] or not nm[k] or nm[i][3] or nm[k][3]: continue
        a,b=sorted([(int(nm[i][1]),nm[i][2]),(int(nm[k][1]),nm[k][2])]); s=sheet[i]==sheet[k]
        if a[0]==b[0]: t="two sides of a leaf"
        elif b[0]==a[0]+1 and a[1]=="v" and b[1]=="r": t="facing pages, same sheet" if s else "facing pages, different sheets"
        elif s: t="same sheet, other leaf"
        elif b[0]==a[0]+1 and a[1]==b[1]: t="next leaf over, same side, different sheets"
        elif b[0]-a[0]>8: t="same group, far apart"
        else: continue
        T[t].append(S[i,k])
r=np.random.default_rng(1)
for t,v in T.items(): v=np.array(v); b=[r.choice(v,len(v)).mean() for _ in range(2000)]; print(f"{t:46s} n {len(v):5d} likeness {v.mean():+.3f}  range {np.quantile(b,.025):+.3f} to {np.quantile(b,.975):+.3f}")
print("\nsheet or quire? (leaf sides left out)")
def split(sel,lab):
    s=[];q=[];o=[];per={}
    for i in range(len(P)):
        for k in range(i):
            if g[i]!=g[k] or not nm[i] or not nm[k] or not sel(i): continue
            if nm[i][1]==nm[k][1]: continue
            if sheet[i]==sheet[k]: s.append(S[i,k])
            elif sheet[i][0]==sheet[k][0]: q.append(S[i,k])
            else: o.append(S[i,k])
    print(f"{lab:16s} same sheet {np.mean(s):+.3f} ({len(s)})  same quire, other sheet {np.mean(q):+.3f} ({len(q)})  other quire {np.mean(o) if o else 0:+.3f} ({len(o)})",end="  ")
    # shuffle which leaf belongs to which sheet, inside quire and group
    leaf={}; 
    for i in range(len(P)):
        if nm[i] and sel(i): leaf.setdefault((sheet[i][0],g[i]),{}).setdefault(nm[i][1],[]).append(i)
    real=np.mean(s); c=0; N=1000
    for _ in range(N):
        sh={}
        for d in leaf.values():
            L=list(d); lab2=[sheet[d[x][0]] for x in L]; r.shuffle(lab2) if False else None
            pm=r.permutation(len(L))
            for x,p_ in zip(L,pm):
                for i in d[x]: sh[i]=lab2[p_]
        v=[S[i,k] for d in leaf.values() for a in d for b in d if a<b for i in d[a] for k in d[b] if sh[i]==sh[k]]
        c+=np.mean(v)>=real
    print(f"shuffled leaves do as well {c} of {N}")
split(lambda i:True,"all"); split(lambda i:g[i][1]=="A","style A"); split(lambda i:g[i][1]=="B","style B")
for h in "123": split(lambda i:g[i][0]==h,"scribe "+h)
