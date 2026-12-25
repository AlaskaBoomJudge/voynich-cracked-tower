"""practice for the border test, every section shape: books, running text, fakes"""
from core import *
for si,sec in enumerate(SEC):
    V,ids=voynich(*SEC[sec]); lens=[len(u) for u in V]; unit=SEC[sec][3]; G0=[len(g) for g in groups(ids,unit)]; del V
    def grp(n):
        g=[];i=0;k=0
        while i<n: z=G0[k%len(G0)]; g.append(list(range(i,min(n,i+z)))); i+=z; k+=1
        return g
    print("==",sec)
    T={}
    for n in["egerton","macerlat","macercas","crescenzi","pozzuoli","stars"]:
        for s in range(3 if n=="egerton" else 1): T[f"{n} {s}"]=shape(book(n),lens,np.random.default_rng([si,s]))[0]
    for n in["platearius","scot","torrella","tratados"]:
        w=[x for _,b in book(n) for x in b]; T[n+" running"]=cut(w[5000:],[[0]*l for l in lens])
    r=np.random.default_rng(si); U=T["egerton 0"]; T["fake near copier"]=copier(U,r,.5,40); T["fake page copier"]=copier(U,r,.3); T["fake dealt"]=deal(U,r); T["fake page taste"]=Flavour(U).draw(r)
    D={"page":40,"par":20}[unit]
    for n,U in T.items(): print(f"  {n:22s} leaf/page borders {border(U,grp(len(U)),D,r)}   all borders {border(U,[list(range(len(U)))],D,r)}  stem all {border(U,[list(range(len(U)))],D,r,1000,'stem')}",flush=True)
