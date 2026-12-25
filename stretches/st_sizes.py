from st_lib import *
print({k:(size(v),len(v),v[len(v)//2][1][:6]) for k,v in tx().items()})
for g,G in guides().items(): print(g,G.n,G.names[:12])
for e in VL: print(e,{n:size(stretch(e,n)) for n in PG},size(VL[e]),len(pages(VL[e])))
print(len(copyb(9907)),len(copyb(6957)))
for n in PG:
    L=stretch("ZL",n); print(" ".join(L[5][1]),"|"," ".join(shufl(L,1)[5][1]),"|"," ".join(seambk(L,1)[5][1]))
