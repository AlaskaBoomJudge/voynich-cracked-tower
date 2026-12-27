import sys; sys.path[:0]=["jumpslide/attack"]
from core import *
rng=np.random.default_rng(1); f=lambda x:f"{x[0]:+.2f} p {x[1]:.3f} n{x[2]}"; NAMES={g:g.split(",")[0] for g in G}
for src in("ZL","IT"):
    P=load(src)
    for use,ns in(("choices",False),("choices",True),("both",False),("both",True)):
        D=acc(P,use,noself=ns); print(f"\n== {src} {use}{' equal words left out' if ns else ''}  line distance 1-2 3-5 6-10 11-20 21-30 31+")
        for g in G:
            print(f"{NAMES[g]:9s}",*[f"{k} {mean(D,k,g).round(1)}" for k in("same","diff","turn")],"leaf",round(np.nansum([d['leaf'][0,0] for s,d in D.items() if s[0]==g and 'leaf' in d])/max(1,sum(d['leaf'][0,1] for s,d in D.items() if s[0]==g and 'leaf' in d))*1e3,2))
        for g in list(G)+[None]:
            print(f"{NAMES.get(g,'all'):9s} page-turn {f(test(*diff(D,'in','turn',g)[:2],rng))} | from 6 lines on {f(test(*diff(D,'in','turn',g,range(2,NB))[:2],rng))} | other paragraph only {f(test(*diff(D,'diff','turn',g)[:2],rng))} | same-other paragraph {f(test(*diff(D,'same','diff',g)[:2],rng))} | fade 1-5 v 11+ {f(test(*diff(D,'in','in',g,(0,1),(3,4,5))[:2],rng))} | fade 6-10 v 21+ {f(test(*diff(D,'in','in',g,(2,),(4,5))[:2],rng))} | other par 3-10 v 21+ {f(test(*diff(D,'diff','diff',g,(1,2),(4,5))[:2],rng))}")
    print("\n",src,"one choice at a time / left out: page-turn jump all sections, plants A; fade 1-5 v 11+ long pages")
    for nm,cols in [(c,[i]) for i,c in enumerate(CH)]+[("without "+c,[j for j in range(6) if j!=i]) for i,c in enumerate(CH)]:
        D=acc(P,"choices",cols=cols); L={s:d for s,d in D.items() if s[0][:5] in("bathi","stars")}; print(f"{nm:24s} jump {f(test(*diff(D,'in','turn')[:2],rng))} | plants A {f(test(*diff(D,'in','turn',SG[0] if 'A' in SG[0] else [g for g in G if 'plants A' in g][0])[:2],rng))} | fade {f(test(*diff(L,'in','in',None,(0,1),(3,4,5))[:2],rng))}")
    D=acc(P,"both"); 
    for g in G:
        v,w,S=diff(D,"in","turn",g); print(NAMES[g],"jump by sheet",dict(zip([s[1] for s in S],v.round(1))),"unweighted",f(test(v,np.ones(len(v)),rng)),"worst p with one sheet out",round(max([test(np.delete(v,i),np.delete(w,i),rng)[1] for i in range(len(v))]),3) if len(v)>3 else "")
    for lab,kw in(("no page-place correction",dict(pos=False)),("top lines kept",dict(tops=True))):
        D=acc(P,"both",**kw); print(lab,*[f"{NAMES.get(g,'all')} {f(test(*diff(D,'in','turn',g)[:2],rng))}" for g in list(G)+[None]])
