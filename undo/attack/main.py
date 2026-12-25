import sys; sys.path.insert(0,"undo/attack")
from lib import *
def run(name,R):
    L=Look(R); Z=lambda z,D=None,q=0:[r for r in R if r["z"]==z and (D is None or r["w"][q] in D)]
    print(f"\n==== {name}: line-first {len(Z('F'))}, inside {len(Z('I'))}, paragraph-first {len(Z('T1'))}, line-last {len(Z('E'))}")
    F,I=Z("F",DF),Z("I",DF)
    print(" CLAIM 2, line-first words starting d s y t p, sign dropped")
    show("all words, matched on sign",gap(F,I,L,drop,"sign",False)); show("all words, sign+length",gap(F,I,L,drop,"sign+length",False))
    for k in ("sign","sign+length","sign+next sign"): show("UNKNOWN AS WRITTEN, "+k,gap(F,I,L,drop,k))
    return L,Z,F,I
if __name__=="__main__":
    A=load(); R=recs(A)
    L,Z,F,I=run("ZL all",R)
    print(" each sign, unknown as written, sign+length")
    for x in "dsytp": show(x,gap([r for r in F if r["w"][0]==x],[r for r in I if r["w"][0]==x],L,drop))
    print(" other cuts on the same or other words (unknown as written, against mid-line words matched the same way)")
    NF,NI=[r for r in Z("F") if r["w"][0] not in DF],[r for r in Z("I") if r["w"][0] not in DF]
    show("line-first NOT flagged: drop first sign",gap(NF,NI,L,drop)); show("flagged: drop second sign",gap(F,I,L,drop2)); show("flagged: drop a random sign",gap(F,I,L,dropr)); show("flagged: drop last sign",gap(F,I,L,dropl))
    show("second word, d s y t p dropped",gap(Z("S",DF),I,L,drop)); show("last word of line, d s y t p dropped",gap(Z("E",DF),I,L,drop)); show("rest of top line, d s y t p dropped",gap(Z("T",DF),I,L,drop))
    G=[r for r in R if r["gap"] and r["z"] not in("F","T1") and r["w"][0] in DF]; show("first word after a drawing",gap(G,[r for r in I if not r["gap"]],L,drop))
    print(" CLAIM 3, paragraph-first words starting p t k f, sign dropped")
    T,TI=Z("T1",DT),Z("I",DT); show("all, sign",gap(T,TI,L,drop,"sign",False))
    for k in ("sign","sign+length","sign+next sign"): show("unknown as written, "+k,gap(T,TI,L,drop,k))
    show("unknown: drop second sign",gap(T,TI,L,drop2))
    for x in "ptkf": show(x+", unknown, sign",gap([r for r in T if r["w"][0]==x],[r for r in TI if r["w"][0]==x],L,drop,"sign"))
    print(" CLAIM 4, line-last words")
    E,EI=Z("E",DE,-1),Z("I",DE,-1); show("m g d s dropped, all, last sign",gap(E,EI,L,dropl,"last",False)); show("m g d s dropped, unknown, last+length",gap(E,EI,L,dropl,"last+length"))
    for t,f in [("m dropped",dropl)]+[(f"m > {x}",lambda w,x=x:w[:-1]+x) for x in("r","l","n","in","iin","y","dy","ol")]: show(t+", unknown",gap(Z("E",{"m"},-1),Z("I",{"m"},-1),L,f,"last"))
    for H in "123": run("ZL scribe "+H,[r for r in R if r["H"]==H])
    for l in "AB": run("ZL style "+l,[r for r in R if r["L"]==l])
    run("ZL, doubtful spaces closed",recs(load("ZL","join")))
    Q=recs(load("IT")); LQ,ZQ,_,_=run("IT2a all",Q); show("claim 3 IT2a unknown, sign",gap(ZQ("T1",DT),ZQ("I",DT),LQ,drop,"sign")); show("claim 4 IT2a unknown, last+length",gap(ZQ("E",DE,-1),ZQ("I",DE,-1),LQ,dropl,"last+length"))
    for H in "123": run("IT2a scribe "+H,[r for r in Q if r["H"]==H])
