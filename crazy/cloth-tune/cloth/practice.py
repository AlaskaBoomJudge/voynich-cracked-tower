import sys;from cloth import *
import time
def say(n,P,B=400):
    t=time.time();o=run(P,B);print(f"{n:46s} lines {sum(len(p['lines']) for p in P):5d}  z {o['z']:5.2f}  p {o['p']:.4f}  {o['where']}   ({time.time()-t:.0f}s)",flush=True)
S=lambda h,i:load.text(f"recut/texts/seam_ZL_{h}_{i}.txt")
r=random.Random(5)
def drift(P,share,r):
    for e in(-1,0,1): P=plant(P,share/3,2,e/2,r)
    return P
part=sys.argv[1]
if part=="plants":
    for h,i in(("1",1),("23",1)):
        for sh in(.01,.02,.05):
            for d,k in((1,0),(4,0),(1,1),(3,-2)): say(f"scribe {h} fake, {sh:.0%} copied {d} up, slant {k}",plant(S(h,i),sh,d,k,r),200)
        for sh in(.05,.1,.2): say(f"scribe {h} fake, tile 5 rows x 11 threads {sh:.0%}",tile(S(h,i),sh,r),200)
        for sh in(.05,.1,.2): say(f"scribe {h} fake, {sh:.0%} copied 2 up, place off by up to 1",drift(S(h,i),sh,r),200)
if part=="fakes":
    for h in("1","23"):
        V=load.voy("ZL",h)
        for i in range(8): say(f"habit-keeping fake scribe {h} #{i}",load.swapped(V,random.Random(i)))
        for i in range(1,5): say(f"join-only fake scribe {h} #{i}",S(h,i))
if part=="texts":
    for f in("selfcopy_1","selfcopy_2","naibbe","latin_clean","italian_clean","german_clean","spanish_clean"): say(f,load.text(f"recut/texts/{f}.txt"))
    for f in("Vienna_2875","latin_egerton","F065_book","F137_magic"): say(f,load.text(f"recut/texts3/{f}.txt"))
    for f in("vergil_georgics","hymns","carmina_burana_songs","archpoet_songs"): say("verse "+f,load.text(f"data/raw/latin_verse/{f}.txt",maxl=2000))
