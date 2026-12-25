"""1 'next': agreement again, blunt cut, but endings swapped only among words with equal stem AND equal next first sign, so ending > next start > next ending (the known join) cannot make the tie.
2 'clip': Latin and others with stems cut short but true endings kept: stem families with tail 2 and 1, two draws."""
from attack import *
def go(j):
    w,c,r,seed=j; T=Tok(get(c),"blunt" if w=="next" else r); n=f"{w} {r} {' '.join(map(str,c))[:44]:44s} seed {seed} "
    if w=="next":
        a0=testA(T,seed=seed)[1]["unlike"]; at={(l,p):i for i,(l,p) in enumerate(zip(T.line,T.pos))}; T.stem=[f"{s}|{T.a[at[l,p+1]] if (l,p+1) in at else '-'}" for s,l,p in zip(T.stem,T.line,T.pos)]
        a=testA(T,seed=seed); return n+f"unlike next word: as in study {a0:.1f} ; next start held too {a[1]['unlike']:.1f} same {a[1]['same']:.1f} movable {a['move']:.2f}"
    b=testB(T,seed=seed); d=testB(T,seed=seed,tail=1); return n+f"tail2 {b['score']:.2f} tail1 {d['score']:.2f} pairs {b['pairs']} kinds of middles {len(set(T.m))} stem length {np.mean([len(w)-len(e) for w,e in zip(T.w,T.e)]):.2f}"
if __name__=="__main__":
    J=[("next",(k,"s2","-",0),"blunt",s) for k in("ZL","IT","joined") for s in(1,2,3)]+[("next",("ZL",h,"-",0),"blunt",1) for h in("s1","s3","all")]+[("next",(k,"s2","Voynich",i),"blunt",1) for k in("parts","copy","chain") for i in(1,2,3,4)]+[("next",("selfcite","s2","-",i),"blunt",1) for i in(1,2,3)]+[("next",("book","s2",b,.15),"blunt",1) for b in("Latin herbal","Latin Bacon","Latin Pliny","Latin Celsus","Latin Scot astrology","Latin Vulgate gospels","Italian Crescenzi","English gospels")]
    J+=[("clip",("clip","s2",b,n),r,1) for b in("Latin herbal","Latin Pliny","Latin Bacon","Italian Crescenzi","Finnish gospels") for n in(3,4,5) for r in("blunt","learned")]+[("clip",("ZL",h,"-",0),r,s) for h in("s1","s2","s3") for r in("blunt","learned") for s in(1,2)]
    with Pool(4) as p, open("middles/attack/out.txt","a",encoding="utf8") as g:
        for s in p.imap(go,J): print(s,flush=True); g.write(s+"\n"); g.flush()
