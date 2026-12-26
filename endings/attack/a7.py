from lib import *
from a4 import *
print("DISTANCE (a page or passage flavor would last; a link between neighbors would not): normal | strict | strict, both words 4+")
f4=lambda x:min(len(x["a"]),len(x["b"]))>3
for n in("Voynich","A","B","IT2a","skribe","Naibbe","Latin herbal"):
    T=load(n)
    for g in(1,2,3): print(f"   {n:13s} {g} apart {show(score(T,lag=g))} | {show(score(T,lag=g,ctrl='start2'))} | {show(score(T,lag=g,ctrl='start2',keep=f4))}",flush=True)
print("\nSIZE: other texts cut to the size and lines of style A; B cut to whole pages of about that size")
A=load("A")
for n in BOOK: T=pour(words(BOOK[n]),A); print(f"   {n:15s} {sum(len(l) for _,L in T for l in L):6d} {show(score(T))} | strict {show(score(T,ctrl='start2'))}",flush=True)
BB=load("B"); nA=sum(len(l) for _,L in A for l in L)
for s in range(4):
    r=random.Random(s); p=BB[:]; r.shuffle(p); c=0;o=[]
    for x in p:
        if c<nA: o.append(x); c+=sum(map(len,x[1]))
    print(f"   B pages, draw {s}  {c:6d} {show(score(o))} | strict {show(score(o,ctrl='start2'))}",flush=True)
print("\nFILLER SHARE and SWAPS, three random runs each: different endings, normal / strict")
for n in("Latin herbal","Latin medicine","Italian","German"):
    T=load(n); s=f"   {n:15s}"
    for p in(.1,.25,.35,.5):
        z=[(lambda U:(score(U)["diff"],score(U,ctrl="start2")["diff"]))(filler(p,True)(T,random.Random(k))) for k in range(3)]; s+=f" | {p:.0%}: "+" ".join("%.0f/%.0f"%x for x in z)
    print(s,flush=True)
