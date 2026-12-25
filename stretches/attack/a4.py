"""The rule in its first wording: 'halves' as the score. Exam, hard cases, Voynich. Also the made-up rows by kind."""
import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),".."))
from st_judge import *
X,C,V,E,D=[load(p) for p in("exam","ctl","voy","hard","dev")]
for n in("star","bath"):
    c=max(top(R,"halves")["halves"] for k,R in C.items() if k.startswith(n)); real=[(k,top(R,"halves")) for k,R in X.items() if k.startswith(n) and not k.endswith(NOG)]; up=[(k,d) for k,d in real if d["halves"]>c]; s=[(k,d) for k,d in up if d["same"]]
    print(n,"cut",round(c,2),"| mark 1",len(up),len(real),"| mark 2",len(s),len(up),"| mark 3",sum(d["agright"] for _,d in s),sum(d["nag"] for _,d in s))
    t=[(k,d) for k,d in s if "gospel" not in k]; a,b=sum(d["agright"] for _,d in t),sum(d["nag"] for _,d in t); print("   without gospels",a,b,round(a/b,2))
    for h in("2 spellings","3 spellings","abbreviated"): r=[top(R,"halves") for k,R in E.items() if k.startswith(n) and k.endswith(h)]; print("  ",h,sum(d["halves"]>c for d in r),len(r),[round(d["halves"],1) for d in r])
    for k,R in V.items():
        if k.startswith(n): print("  ",k,[(round(d["halves"],2),d["guide"],d["nag"]) for d in sorted(R,key=lambda d:-d["halves"])[:3]])
    for k in NOG: R=X[n+"|"+k]; print("  ",k,round(top(R,"halves")["halves"],1),top(R,"halves")["guide"])
