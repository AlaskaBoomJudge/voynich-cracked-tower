import sys,time;from tune import *;import tunes
def say(n,P,B=100):
    t=time.time();o=run(P,B);print(f"{n:48s} signs {sum(len(w) for p in P for l in p['lines'] for w in l):6d}  z {o['z']:6.2f}  p {o['p']:.4f}  {o['where']}: seen {o['seen']}, {o['ratio']:.2f} x chance  ({time.time()-t:.0f}s)",flush=True)
S=lambda h,i:load.text(f"recut/texts/seam_ZL_{h}_{i}.txt")
r=random.Random(5);part=sys.argv[1]
if part=="plants":
    for k in("real, moved","real, level","made, moved","made, level"): say("tunes "+k,tunes.pages(k,1200,r))
    for q in(.5,.2): say(f"made, moved, {q:.0%} of phrases return",tunes.pages("made, moved",1200,r,q))
    for h in("1","23"):
        for q in(.02,.05,.1,.2,.4): say(f"scribe {h} fake with {q:.0%} tune",tunes.mixed(S(h,1),q,r))
if part=="fakes":
    for h in("1","23"):
        V=load.voy("ZL",h)
        for i in range(10): say(f"habit-keeping fake scribe {h} #{i}",load.swapped(V,random.Random(1000+i)))
        for i in range(1,5): say(f"join-only fake scribe {h} #{i}",S(h,i))
if part=="texts":
    for f in("selfcopy_1","selfcopy_2","naibbe","latin_clean","italian_clean","german_clean","spanish_clean"): say(f,load.text(f"recut/texts/{f}.txt",maxl=2000))
    for f in("Vienna_2875","latin_egerton","F065_book","F137_magic"): say(f,load.text(f"recut/texts3/{f}.txt",maxl=2000))
    for f in("vergil_georgics","hymns","carmina_burana_songs"): say("verse "+f,load.text(f"data/raw/latin_verse/{f}.txt",maxl=2000))
