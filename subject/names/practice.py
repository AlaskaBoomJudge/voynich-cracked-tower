"""Practice: real books cut to each section's page lengths, running text without entries, damaged text and fakes. Nothing but page lengths and leaf grouping comes from the Voynich."""
import sys; from core import *
def look(U,G,D,rng,nm=None,fz=False,R=200,fakes=20,B=2000):
    """all measures for one text"""
    o=stats(U,"stem")[2]; S=np.array([stats(shift(U,rng),"stem")[2] for _ in range(R)]); c=calibrate(U,rng); d={}
    d["pull"]=(round(float(o),2),round(float(S.mean()),2),round((1+(S>=o-1e-12).sum())/(R+1),4))
    d["borders"]=border(U,[list(range(len(U)))],D,rng,B); d["leaf"]=border(U,G,D,rng,B)
    s=specials(U,"exact",2); h=shapes(U,s,rng); Z=[shapes(X,specials(X,"exact",2),rng) for X in (copier(U,rng,c) for _ in range(fakes))]
    Q=[shapes(X,specials(X,"exact",2),rng) for X in (deal(U,rng) for _ in range(fakes))]
    d["copy rate"]=round(c,2)
    for k in("n","lean","gap","kin","one","more"): z=[x[k] for x in Z]; d[k]=(h[k],f"copier {np.mean(z):.2f}+-{np.std(z):.2f}",f"dealt {np.mean([x[k] for x in Q]):.2f}")
    if nm:
        cn=[sum(isname(w,N,fz) for w in u) for u,N in zip(U,nm)]; d["name uses 0/1/2/3+"]=[sum(x==0 for x in cn),sum(x==1 for x in cn),sum(x==2 for x in cn),sum(x>2 for x in cn)]
        t=[x for x in s if x[6]==0]; r=[isname(x[1],nm[x[0]],fz) for x in t]; al=[isname(x[1],nm[x[0]],fz) for x in s]; d["best word is the name"]=f"{sum(r)} of {len(t)} pages with a special word; {sum(cn[x[0]]>1 for x in t)} of them use the name twice"; d["name among special"]=f"{sum(al)} of {len(s)}"
        q=[x for x,a in zip(s,al) if a]; d["lean of names"]=shapes(U,q,rng)["lean"] if q else None
    return d
def show(n,U,d): print(f"{n:34s} {len(U)} units {sum(map(len,U))} words"); [print(f"      {k:20s} {v}") for k,v in d.items()]; sys.stdout.flush()
if __name__=="__main__":
  for si in map(int,sys.argv[1:]):
    sec=list(SEC)[si]; V,ids=voynich(*SEC[sec]); lens=[len(u) for u in V]; unit=SEC[sec][3]; G0=[len(g) for g in groups(ids,unit)]; del V; D={"page":40,"par":20}[unit]
    def grp(n):
        g=[];i=0;k=0
        while i<n: z=G0[k%len(G0)]; g.append(list(range(i,min(n,i+z)))); i+=z; k+=1
        return g
    print("==",sec); T=[]
    for n in ["egerton","macerlat","macercas","crescenzi","pozzuoli","stars"]:
        for s in range(4 if n=="egerton" else 1):
            U,nm=shape(book(n),lens,np.random.default_rng([si,s])); E=U if not T else E
            if len(U)>7: T.append((f"{n} {s}",U,nm))
    for n in ["platearius","scot","torrella","tratados"]:
        w=[x for _,b in book(n) for x in b]; a=int(np.random.default_rng(si).integers(0,max(1,len(w)-sum(lens)))); T.append((n+" running, no entries",cut(w[a:],[[0]*l for l in lens]),None))
    r=np.random.default_rng([si,77]); U=E; N0=T[0][2]
    T+=[("egerton, half in 2 odd spellings",loose(U,r,.5),None),("egerton, always odd spelling (2)",loose(U,r,1),None),("fake dealt",deal(U,r),None),("fake near copier",copier(U,r,.5,40),None),("fake near copier strong",copier(U,r,.9,150,.6),None),("fake page copier .15",copier(U,r,.15),None),("fake page copier .4",copier(U,r,.4),None),("fake letter chain",chain(U,r),None),("fake page taste",Flavour(U).draw(r),None)]
    for f in("selfcopy_1","seam_ZL_1_1","seam_ZL_23_1"): T.append(("fake "+f,cut([join(x) for x in open(Rt+f"/recut/texts/{f}.txt",encoding="utf8").read().split()]*3,[[0]*l for l in lens]),None))
    for n,U,nm in T:
      if n.startswith(os.environ.get("ONLY","")): show(n,U,look(U,grp(len(U)),D,np.random.default_rng([si,len(n)]),nm,n[:4]=="cres"))
