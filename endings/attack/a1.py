from lib import *
print("words",NW,"| same | different endings, +- from pages")
for n in list(BOOK)+["Voynich","A","B","H1","H2","H3","IT2a","skribe","skribeA","Timm","Naibbe"]:
    T=load(n); s=score(T); print(f"{n:15s} {sum(len(l) for _,L in T for l in L):6d} 2 signs {show(s)} | strict {show(score(T,ctrl='start2'))} | shuffled {show(score(shuf(T)))}\n     {cells(s)}",flush=True)
