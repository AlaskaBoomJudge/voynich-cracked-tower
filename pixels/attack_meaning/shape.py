import sys; sys.path.insert(0,"pixels")
from cliff2 import *
C=chunks(P,c=f6); print(len(P),len(C)); 
for n,s in(("1","1"),("23","23")):
    Q=[p for p in P if meta[p[0]].get("H","") in tuple(s)]; C=chunks(Q,c=f6); k=Counter(z[0] for z in C); print(n,len(Q),"pages; chunks per page",sorted(k.values()),"groups",Counter(z[1] for z in C),"words",sum(len(l[0]) for _,L in Q for l in L))
