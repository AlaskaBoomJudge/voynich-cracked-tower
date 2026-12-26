"""If the edge causes it, it should fade where the line stops well short of the edge. Room = how far the line's last sign ends left of the page's usual right end (photo position, in sign rooms)."""
from groups import *
from scipy import stats
A,P=load(); M={(r["p"],r["line"]):(r["X0"],r["z"]) for r in pickle.load(open("squeeze/attack/strips.pkl","rb"))}; rng=np.random.default_rng(8)
fin={}
for x in open("data/raw/zl/ZL3b-n.txt",encoding="latin-1"):
    m=re.match(r"<(f\w+)\.(\w+),(.)(\w)(\w?)>\s*(.*)",x)
    if m and m[4]=="P": fin[m[1],m[2]]="<$>" in m[6]
R=np.array([M[o["p"],o["line"]][0]+o["en"][-1]*M[o["p"],o["line"]][1] for o in A]); by=defaultdict(list); [by[o["p"]].append(r) for o,r in zip(A,R)]
room=np.array([(np.percentile(by[o["p"]],75)-r)/(M[o["p"],o["line"]][1]*U) for o,r in zip(A,R)])
goodline=[]
for o in A:
    k=np.cumsum([0]+[len(x[0]) for x in o["W"]]); goodline.append(abs(o["en"][-1]-o["bx2"][-1])<1.5*U and len(o["W"])>=4 and not any(x[3]=="|" for x in o["W"][:-1]))
L=defaultdict(list); [L[d["li"]].append(d) for d in P]; ROW=[]
for li,v in L.items():
    if not goodline[li]: continue
    o=A[li]; n=len(o["W"]); s=[d for d in v if d["cut"]]; m=[d["g"] for d in s if 1<=d["q"]<=n-4]; l=[d for d in s if d["q"]==n-2]
    lastw=o["W"][-1][0]; j=inner(lastw) is not None; prev=o["W"][-2][0][-1:] in("y","n")
    ROW.append(dict(p=o["p"],room=room[li],fin=fin.get((o["p"],o["loc"])),d=(l[0]["g"]-np.mean(m)) if l and len(m)>=2 else np.nan,j=j,risk=j or prev,len=len(lastw)))
def b(f,V,n=1000):
    g=defaultdict(list); [g[r["p"]].append(r) for r in V]; pp=list(g.values()); return np.nanpercentile([f([r for i in rng.integers(0,len(pp),len(pp)) for r in pp[i]]) for _ in range(n)],[2.5,97.5]).round(3).tolist()
sh=lambda V:np.nanmean([r["d"] for r in V]); jr=lambda V:sum(r["j"] for r in V)/max(1,sum(r["risk"] for r in V))
print("lines",len(ROW))
for nm,f in(("reaches the edge (room under 1 sign)",lambda r:r["room"]<1),("1 to 4 signs of room",lambda r:1<=r["room"]<4),("4 to 10",lambda r:4<=r["room"]<10),("10 or more",lambda r:r["room"]>=10),("10+, paragraph's last line",lambda r:r["room"]>=10 and r["fin"])):
    V=[r for r in ROW if f(r)]; print(f"{nm:38s} lines {len(V):4d} last space against own middle {sh(V):+.3f} {b(sh,V)} | joined {sum(r['j'] for r in V)}/{sum(r['risk'] for r in V)} = {100*jr(V):.1f}% {b(jr,V)}")
diff=lambda V:sh([r for r in V if r["room"]>=10])-sh([r for r in V if r["room"]<1]); print("difference in tightening, 10+ minus at the edge",round(diff(ROW),3),b(diff,ROW))
dj=lambda V:jr([r for r in V if r["room"]>=10])-jr([r for r in V if r["room"]<1]); print("difference in joined share",round(dj(ROW),3),b(dj,ROW))
print("ALL PLACES after y/n before the last 1-2 signs (joined, doubtful, clear), gap bins of 0.1 from 0")
def h(sel): return np.histogram([min(d["g"],1.49) for d in sel],np.arange(0,1.51,.1))[0]
T=[d for d in P if goodline[d["li"]] and d["c"] in "yn" and d["q"]>0 and (d["grp"]=="a" and len(d["tail"])<=2 or d["cut"] and d["grp"] in("c","f") and d["q"]==d["n"]-2 and len(A[d["li"]]["W"][-1][0])<=2)]
for g in("a","f","c"): print("  ",{"a":"joined","f":"doubtful","c":"clear"}[g],h([d for d in T if d["grp"]==g]))
print("   total",h(T))
C,E=pickle.load(open("squeeze/checked.pkl","rb")); print("odd checked line-end gaps (touching or over .6):",[(d["p"],d["loc"],un(d["word"]),round(d["g"],2)) for d in C if d["grp"]=="a" and (d["g"]<.04 or d["g"]>.6)])
