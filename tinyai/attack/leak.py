from common import *
S=defaultdict(list)
for n in ORDER: S[sheet(n)].append(n)
print(len(S),"sheets")
for k,v in S.items(): print(k,"group",sorted({f[n] for n in v}),v)
print("group signs", {k:{L:sum(len(s) for n,s,_ in P if f[n]==k and meta[n].get("L")==L) for L in("A","B",None)} for k in range(8)})
# leaf split over sheets?
lf=defaultdict(set)
for n in ORDER: lf[re.match(r"f\d+|fRos",n)[0]].add((sheet(n),f[n]))
print("leaves split over groups:",{k:v for k,v in lf.items() if len({x[1] for x in v})>1})
# facing / same quire etc: long repeats between test sheet and training
# do files match folds?
for k in range(8):
    z=np.load(f"tinyai/gpu/f{k}_s1.npz"); print(k,set(z.files)=={n for n in ORDER if f[n]==k},end=" ")
print()
# duplicated lines across pages?
c=defaultdict(set)
for n,L in PG:
    for i,(l,_,_) in enumerate(L):
        if len(l)>=4: c[" ".join("".join(w) for w in l)].add((n,i))
print("identical whole lines (4+ words) on different places:",[(k,v) for k,v in c.items() if len(v)>1])
g=defaultdict(set)
for n,s,W in P:
    w=[x[2] for x in W]
    for i in range(len(w)-4): g[tuple(w[i:i+5])].add(n)
print("5-word runs on 2+ pages:",[(k,v) for k,v in g.items() if len(v)>1])
# surprise.json vs npz
d=[]
for n,s,W in P:
    z=np.load(f"tinyai/gpu/f{f[n]}_s1.npz")[n] if False else None
