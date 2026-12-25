"""Is it the picture or the place? Chance tests with whole sheets, ZL and IT, and with words beside drawing gaps left out."""
import sys; sys.path.insert(0,"../words")
from words import *
from itertools import combinations
import words, inspect
src=inspect.getsource(words.voy).replace('t=re.sub(r"<->",".",t)','t=re.sub(r"[^.,\\s<>]*[.,\\s]*<->[.,\\s]*[^.,\\s<>]*",".?.",t)').replace("def voy","def voygap"); exec(src)
C=Clf(*loadp("scribe1 plants v jars")[:2])
def ALL(A,B):
    f=feats(A,B); p=C.p(f[None])[0]; return f[8],f[3],p[2]+p[3],p[1]+p[3]
for t,D in(("ZL",voy()),("IT",voy("IT")),("ZL no words beside drawing gaps",voygap())):
    H=D["1","A","H"]; J=list(D["1","A","P"].values()); E=[H[k] for k in H if k[0] not in "OQ"]; L=[H[k] for k in H if k[0] in "OQ"]
    print("\n##",t,"words early plants",sum(map(len,E)),"late plants",sum(map(len,L)),"jars",sum(map(len,J)))
    for nm,a,b in(("all plants v jars",E+L,J),("early plants v jars",E,J),("early v late plants",E,L),("late plants v jars",L,J)): o=ALL(a,b); print(f"  {nm:22s} movement {o[0]:.2f} spelling {o[1]:.2f} shift {o[2]:.2f} subject {o[3]:.2f}")
    al=E+L; o=ALL(E,L); R=[]
    for s in combinations(range(len(al)),2): R.append(ALL([al[i] for i in range(len(al)) if i not in s],[al[i] for i in s])[:2])
    R=np.array(R); print(f"  early v late: any 2 of the 24 plant sheets differ this much from the rest: movement p {np.mean(R[:,0]>=o[0]-1e-9):.3f}, spelling p {np.mean(R[:,1]>=o[1]-1e-9):.3f} (n {len(R)})")
    ol=ALL(L,J)[0]; Q=np.array([ALL([E[i],E[j]],J)[0] for i,j in combinations(range(len(E)),2)]); print(f"  jars v late plants {ol:.2f}; jars v any 2 early plant sheets: middle {np.median(Q):.2f}, share as SMALL as late {np.mean(Q<=ol):.3f}")
    x=L+J; R=[ALL([x[i] for i in s],[x[i] for i in range(5) if i not in s])[0] for s in combinations(range(5),2)]; print(f"  late plants v jars, the 10 ways to deal 5 sheets 2/3: rank of true deal {1+sum(q>ol+1e-9 for q in R)} of 10; all {np.round(sorted(R)[::-1],2).tolist()}")
    f=lambda S,w:1000*sum(s.count(w) for s in S)/sum(map(len,S)); print("  per 1000 early plants / late plants / jars:"," ".join(f"{w} {f(E,w):.0f}/{f(L,w):.0f}/{f(J,w):.0f}" for w in("okeol","qokeol","okeey","qokeey","Ceol","ol","aiin","or","Cy","Ty","Cor","Col","dy","daiin")))
