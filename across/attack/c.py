"""Leaf arrow with Astra's pch bottom habit taken out, and with the sheet as the unit."""
import sys; sys.path[:0]=["across/attack"]
from a import *
r=np.random.default_rng(4); sh=[[LV.index(s[x][:-1]) for x,y in(("af","ab"),("bf","bb")) if y in s] for s in SP]
for e in("ZL","IT"):
    P=text(e)
    for lab,bad in(("all words",""),("no word with p or f","pfPF"),("no word with any tall sign","ktpfKTPF")):
        Q={n:[([w for w in l[0][:-1] if not set(w)&set(bad)]+["x"],*l[1:]) for l in P[n]] for n in NS}
        d,p,q,_=test(mat(Q,NS),LV,r,1000); s=np.array([d[i].mean() for i in sh]); print(e,lab,f"{d.mean():+.3f} plus {(d>0).sum()}/11 flip {p:.4f} lines {q:.4f} | by sheet",s.round(2),"flip of 6 sheets %.3f (smallest possible .031)"%flip(s))
