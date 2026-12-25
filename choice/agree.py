"""How often do ZL and IT2a disagree about the first word, and how many bits of the leftover can misreading explain?"""
from base import *
Z,I=[{l["id"]:l for _,L in build(s) for l in L if l["s"] is not None} for s in ("ZL","IT")]
k=[x for x in Z if x in I]; print("lines in both",len(k))
for nm,q in (("all",k),("clean in either",[x for x in k if Z[x]["clean"] or I[x]["clean"]])):
    d=[x for x in q if Z[x]["w"][0][0]!=I[x]["w"][0][0]]; s=[x for x in q if Z[x]["s"]!=I[x]["s"]]; b=[x for x in q if Z[x]["s"]!="-" and I[x]["s"]!="-"]
    c=Counter((Z[x]["s"],I[x]["s"]) for x in b); n=len(b); cx,cy=Counter(Z[x]["s"] for x in b),Counter(I[x]["s"] for x in b); mi=sum(v/n*np.log2(v*n/cx[a]/cy[e]) for (a,e),v in c.items()); h=-sum(v/n*np.log2(v/n) for v in cx.values())
    print(nm,len(q),"first sign differs %.1f%%"%(100*len(d)/len(q)),"added state differs %.1f%%"%(100*len(s)/len(q)),"| both added",n,"sign differs %.1f%%"%(100*np.mean([Z[x]['s']!=I[x]['s'] for x in b])),"noise bits per sign H(ZL given IT) %.3f"%(h-mi),Counter((Z[x]["w"][0][0],I[x]["w"][0][0]) for x in d).most_common(8))
