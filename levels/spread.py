"""Are the middles used evenly across A and B, and across pages? Same cut learned on both texts together."""
import sys; sys.argv=["x"]; exec(open("levels/anchors.py",encoding="utf8").read().split("def show(")[0])
lv=open("levels/levels.py",encoding="utf8").read(); exec("def edges"+lv.split("def edges")[1].split("LV=[")[0])
def sty(s): return [[w for l in L for w in l[0]] for nn,L in PG if (meta.get(nn) or {}).get("L")==s]
def layers(PA,PB):
    e=edges([w for P in(PA,PB) for p in P for w in p]); f={"whole":lambda w:w,"middle":lambda w:e[w][1],"beginning":lambda w:e[w][0] or "-","ending":lambda w:e[w][2] or "-","no beginning":lambda w:e[w][1]+e[w][2],"no ending":lambda w:e[w][0]+e[w][1]}
    return {k:([[g(w) for w in p] for p in PA],[[g(w) for w in p] for p in PB]) for k,g in f.items()}
def ov(X,Y):
    a,b=[Counter(w for p in P for w in p) for P in(X,Y)]; na,nb=sum(a.values()),sum(b.values()); return sum(min(a[w]/na,b[w]/nb) for w in a)
def res(PA,PB):
    o={}
    for k,(X,Y) in layers(PA,PB).items():
        w=[x for p in X+Y for x in p]; nx=sum(map(len,X)); s=[]
        for _ in range(5): q=[w[i] for i in rng.permutation(len(w))]; s.append(ov([q[:nx]],[q[nx:]]))
        # page spread of the 30 commonest: extra page-to-page variation beyond luck
        P=[p for p in X+Y if len(p)>=60]; N=np.array([len(p) for p in P]); c=[Counter(p) for p in P]; ph=[]
        for u,_ in Counter(w).most_common(30): x=np.array([d[u] for d in c]); m=x.sum()/N.sum()*N; ph.append(((x-m)**2).sum()/m.sum())
        o[k]=(100*ov(X,Y)/np.mean(s),np.median(ph))
    return o
K=["whole","no beginning","no ending","middle","beginning","ending"]
print("shared use of the two halves, 100 = as alike as if dealt out at random   |   clumping over pages of the 30 commonest, 1 = luck\n"+" "*36+" ".join(f"{k:>12s}" for k in K))
def pr(n,a,b): r=res(a,b); print(f"{n:36s}"+" ".join(f"{r[k][0]:5.0f} /{r[k][1]:5.1f}" for k in K),flush=True)
A_,B_=sty("A"),sty("B"); pr("VOYNICH A / B",A_,B_); pr("Voynich A / A (alternate pages)",A_[::2],A_[1::2]); pr("Voynich B scribe 2 / scribe 3",voy("2"),voy("3"))
for n,a,b in J: pr(n,book(a,11300),book(b,21700))
pr("Latin medicine, one book in two",book(J[0][2],30000,0)[:66],book(J[0][2],30000,0)[66:])
X,Y=layers(A_,B_)["middle"]; a,b=[Counter(w for p in P for w in p) for P in(X,Y)]; na,nb=sum(a.values()),sum(b.values()); nice=lambda w:(w.replace("C","ch").replace("S","sh").replace("K","ckh").replace("T","cth").replace("P","cph").replace("F","cfh") or "(nothing)")
print("\nmiddles per 1,000 words: A, B"); 
for w,_ in (a+b).most_common(28): print(f"{nice(w):10s}{1000*a[w]/na:7.1f}{1000*b[w]/nb:7.1f}")
e=edges([w for P in(A_,B_) for p in P for w in p]); print("\ncuts:",[(nice(w),tuple(nice(x) if x else "-" for x in e[w])) for w in("daiin","Cedy","Col","qokeedy","okaiin","Sol","Cor","qokain","or")])
