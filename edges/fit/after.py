"""Added AFTER seeing the result (side checks only)."""
import json,random,numpy as np,real,score
from voy import *; from practice import *; from realrun import multi
from collections import Counter
print("1. ink line ends instead of rectangles, scribe 3 stars"); IK=json.load(open("ink_ends.json"))
o,inf=build("ZL","3","S")
for x in o:
    for d in x["lines"]:
        v=IK[x["page"]].get(d["locus"]); d["R"]=np.nan if v is None else v; d["ok"]=d["ok"] and d["R"]==d["R"]
T=score.table(o,inf["med"]); print({w:{k:round(v,3) for k,v in full(T,[x["sheet"] for x in o],999,0,w).items()} for w in "MPN"},flush=True)
print("2. all scribes in one")
for code in("ZL","IT"):
    A=[];S=[]
    for s in("3","2","1","4","5"):
        p,i=build(code,s)
        if not p: continue
        t=score.table(p,i["med"])
        if len(t): t[:,0]+=len(S); A.append(t)
        S+=[x["sheet"] for x in p]
    print(code,{k:round(v,3) for k,v in full(np.concatenate(A),S).items()},flush=True)
print("3. own first word and the space left (the line-own placebo) in the fakes, scribe 3 shapes")
o,inf=build("ZL","3","S"); sh=shape(o,inf["med"]); r=random.Random(11)
for kind in(2,3,4,5):
    z=[]
    for i in range(12):
        pg=pour(sh,stream(("selfcopy","seam","latin","italian")[i%4],inf["nat"],inf["med"],r),kind,inf["med"],inf["gap"],inf["resid"],r)
        for x in pg:
            for a,b in zip([None]+x["lines"],x["lines"]): b["own"]=a["W"] if a else np.nan
        z.append(score.link(score.table(pg,inf["med"],"own")))
    print("kind",kind,"mean %.3f, range %.3f to %.3f"%(np.mean(z),min(z),max(z)),flush=True)
print("4. unmarked split words: last word + next first word glued, known as a word elsewhere; against first words shuffled in the page")
def glue(pages,name):
    c=Counter(w.lower() for x in pages for d in x["lines"] for w in d["words"][1:-1]); rr=random.Random(0); E=[[(a["words"][-1].lower().strip("¬-=⸗"),b["words"][0].lower()) for a,b in zip(x["lines"],x["lines"][1:]) if not a["end"] and not a["draw"] and not b["draw"]] for x in pages]
    f=lambda E:sum(c[a+b]>=2 for e in E for a,b in e); n=sum(map(len,E)); s=f(E); z=[]
    for _ in range(300):
        q=[]
        for e in E:
            b=[y for _,y in e]; rr.shuffle(b); q.append(list(zip([x for x,_ in e],b)))
        z.append(f(q))
    print("  %-16s line ends %d, glued words found %.1f%%, by luck %.1f%% (z %+.1f)"%(name,n,100*s/n,100*np.mean(z)/n,(s-np.mean(z))/max(np.std(z),1e-9)),flush=True)
for n in real.NAMES: glue(real.load(n)[0],n)
for code in("ZL","IT"):
    for s in("3","2","23","1"): glue(build(code,s)[0],"%s scribe %s"%(code,s))
