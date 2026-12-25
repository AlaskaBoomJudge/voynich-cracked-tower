import sys; exec(open("levels/spread.py",encoding="utf8").read().split("K=[")[0])
w=[x for nn,L in PG for l in L for x in l[0]]; e=edges(w); N=len(w); nice=lambda w:(w.replace("C","ch").replace("S","sh").replace("K","ckh").replace("T","cth").replace("P","cph").replace("F","cfh") or "(none)")
print("words",N,"different",len(set(w)))
for i,n in enumerate(("beginnings","middles","endings")):
    c=Counter(e[x][i] for x in w); v=[k for _,k in c.most_common()]; cum=np.cumsum(v)/N
    print(f"\n{n}: {len(c)} kinds incl. none; once {sum(k==1 for k in v)}; ten or more {sum(k>=10 for k in v)}; needed for half {int((cum<.5).sum())+1}, 80% {int((cum<.8).sum())+1}, 90% {int((cum<.9).sum())+1}")
    print(", ".join(f"{nice(k)} {100*x/N:.1f}" for k,x in c.most_common(40)))
m={e[x] for x in set(w)}; print("different combinations",len(m))
