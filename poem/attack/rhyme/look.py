import sys; sys.path.insert(0,".")
from practice import *
import time
for n,P in {**RH,**UN}.items():
    L=[l[0] for p in P for l in p]; print(n,len(L),"words",sum(map(len,L)),"letters/line %.1f sd %.1f"%(np.mean([sum(map(len,l)) for l in L]),np.std([sum(map(len,l)) for l in L])),"distinct lines",len(set(map(tuple,L))),"ends:",Counter(l[-1][-1] for l in L).most_common(8), "x-words",sum(w=="x" for l in L for w in l))
    c=[l[-1][-2:] for l in L]; print("   same last2 dist1-4",[round(np.mean([a==b for a,b in zip(c,c[d:])]),2) for d in (1,2,3,4)], "words commonest line", Counter(map(tuple,L)).most_common(1))
for h in("1","23","2","3"):
    t=time.time();P=voy("zl/ZL3b-n.txt",h);L=[l[0] for p in P for l in p]; print("V",h,len(P),"pages lines",len(L),"median lines/page",np.median([len(p) for p in P]),"words",sum(map(len,L)),"letters/line %.1f"%np.mean([sum(map(len,l)) for l in L]),Counter(l[-1][-1] for l in L).most_common(8),"distinct last2",len(set(l[-1][-2:] for l in L)))
    z=rhyme(P);print(z,time.time()-t)
# how many line ends lost their real last word to '?' filter
t=open(R+"zl/ZL3b-n.txt",encoding="utf8",errors="replace").read(); bad=tot=0
for l in t.split("\n"):
    m=re.match(r"<f\w+\.\w+,(.)P(.)>\s*(.*)",l)
    if m:
        s=re.sub(r"\[([^:\]]*):[^\]]*\]",r"\1",m[3]); s=re.sub(r"<->",".",s); s=re.sub(r"<[^>]*>|[{}']","",s); w=[x for x in re.split(r"[.,\s]+",s) if x]
        if w: tot+=1; bad+=("?" in w[-1] or "@" in w[-1])
print("lines whose last word is dropped:",bad,tot)
