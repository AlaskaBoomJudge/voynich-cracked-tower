"""After the fact (not a preset mark): how the main score depends on how strongly a text ties its own neighbours, and mark 3 counted only on words the guide list holds."""
from st_judge import *
CUT={"star":.36,"bath":.39}; C=load("ctl"); CUT={n:max(top(R)["wagree"] for k,R in C.items() if k.startswith(n)) for n in CUT}; print("cuts",CUT)
for n in CUT:
    P=[(R[0]["own"],top(R)["wagree"],k) for p in("exam","hard") for k,R in load(p).items() if k.startswith(n+"|") and not k.endswith(("french_412","dutch_herne"))]
    for a,b in((-99,15),(15,30),(30,60),(60,120),(120,9999)):
        r=[x for x in P if a<=x[0]<b]; print(n,f"own {a} to {b}: {sum(x[1]>CUT[n] for x in r)} of {len(r)} above cut",[(round(x[0]),round(x[1],2),x[2].split('|',1)[1][:34]+"|"+x[2].split('|')[-1][:4]) for x in r] if b<=60 else "")
    c=[R[0]["own"] for k,R in C.items() if k.startswith(n)]; print("  controls own",min(c),max(c))
L=load("ladder"); print("\nagreed words right, by size")
for h in("clean","2 spellings","abbreviated"):
    for s in(4000,7000,10000,15000,20000,40000,80000):
        r=[R[0] for k,R in L.items() if k.startswith(f"{s}|") and k.endswith(h)]; print(f"  {h:12s}{s:6d} {sum(d['sureright'] for d in r)} of {sum(d['nsure'] for d in r)} = {100*sum(d['sureright'] for d in r)/max(1,sum(d['nsure'] for d in r)):.0f}%; books with 40% right or more {sum(d['right']>=.4*d['of'] for d in r)} of {len(r)}; books at 60% {sum(d['right']>=.6*d['of'] for d in r)}")
X=load("exam"); print("\nmean share right by same-tongue guide; and wrong-tongue guides above the cut")
for n in CUT:
    for g in("Latin medieval","Latin all","Latin star","Latin bath","Latin Bible","Castilian all","Castilian star","Spanish Bible","Italian","Italian Bible","German medieval","German Bible"):
        r={k.split("|")[1]:d["right"]/d["of"] for k,R in X.items() if k.startswith(n) for d in R if d["guide"]==g and d["same"]}
        print(f"  {n} {g:16s} {np.mean(list(r.values())):.2f} over {len(r)}",{k.split('_')[1][:9]:round(v,2) for k,v in r.items()})
    r=[(max(d["wagree"] for d in R if not d["same"]),k) for k,R in X.items() if k.startswith(n)]; print("  some wrong-tongue guide above the cut:",sum(a>CUT[n] for a,_ in r),"of",len(r)); b=[max(d["right"]/d["of"] for d in R if d["same"]) for k,R in X.items() if k.startswith(n) and not k.endswith(NOG)]; print("  best same-tongue guide, share right: median",round(np.median(b),2),"; 40% or more in",sum(x>=.4 for x in b),"of",len(b))
    c=[top(R)["right"]/top(R)["of"] if top(R)["same"] else 0 for k,R in X.items() if k.startswith(n) and not k.endswith(NOG)]; print("  guide picked without a key, share right: median",round(np.median(c),2))
F=load("even")
for n in CUT:
    for t in("Latin","Castilian"):
        a=[top(R) for k,R in F.items() if k.startswith(n) and k.split("|")[1].startswith("five") and t in k]; b=[top(R) for k,R in F.items() if k.startswith(n) and "one book "+{"Latin":"latin","Castilian":"castilian"}[t] in k]; f=lambda z:f"score {np.mean([d['wagree'] for d in z]):.2f} right {np.mean([d['right']/d['of'] for d in z]):.2f} n {len(z)}"; print(n,t,"five mixed:",f(a),"| one book:",f(b))
