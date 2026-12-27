"""Claims 3, 4, 5. Own counts."""
import sys; sys.path.insert(0,"human/attack_book"); from c1 import *; import zipfile,unicodedata
from collections import Counter,defaultdict
def ci(num,den,B=4000):
    n,d=np.array(num,float),np.array(den,float); i=r.integers(0,len(n),(B,len(n))); q=n[i].sum(1)/np.maximum(d[i].sum(1),1e-9); return f"{n.sum():.0f}/{d.sum():.1f} = {n.sum()/d.sum():.2f} [{np.percentile(q,2.5):.2f},{np.percentile(q,97.5):.2f}]"
def two(a,b,B=4000):
    f=lambda x,i:x[0][i].sum(1)/x[1][i].sum(1); q=[f(x,r.integers(0,len(x[0]),(B,len(x[0])))) for x in (np.array(a).T,np.array(b).T)]; return np.percentile(q[0]-q[1],[2.5,97.5]).round(2)
P,H=read()
print("CLAIM 3")
TALL={132,133,134,137,139,146,148,149,151,155,156,159,161,162,167,168,176,177,178,179,180,181,182,183,184,186,188,196,199,216,245}
W=[]
for p,L in P.items():
    if len(L)<6: continue
    for i,l in enumerate(L):
        for j,w in enumerate(l["raw"]):
            c=[int(x) for x in re.findall(r"@(\d+);",w)]; le=re.findall(r"[bjuvxz]",re.sub(r"<[^>]*>|\{[^}]*\}","",w))
            W.append(dict(p=p,pos=i/(len(L)-1),top=l["top"],first=j==0,last=j==len(l["raw"])-1,tall=any(x in TALL for x in c),plain=bool(le) or any(x not in TALL for x in c),letter=bool(le),code=bool([x for x in c if x not in TALL]),x="x" in le,le=le,g=bool(re.search("[tkpf]",w)) or any(x in TALL for x in c),pf=bool(re.search("[pf]",w)),h=H[p].get("H"),L=H[p].get("L"),I=H[p].get("I"),n=l["n"],w=w))
by=defaultdict(list); [by[x["p"]].append(x) for x in W]
def test(name,odd,where,pool=lambda x:True):
    o=[];e=[]
    for v in by.values():
        v=[x for x in v if pool(x)]; k=sum(odd(x) for x in v)
        if k: o.append(sum(odd(x) and where(x) for x in v)); e.append(k*sum(map(where,v))/len(v))
    print(f"  {name:66s}",ci(o,e) if sum(e) else "-")
O=lambda x:x["tall"] or x["plain"]; pl=lambda x:x["plain"]; ta=lambda x:x["tall"]; top=lambda x:x["top"]; nt=lambda x:not x["top"]
print("  words odd",sum(map(O,W)),"tall kind",sum(map(ta,W)),"not tall",sum(map(pl,W)))
test("all odd, top line",O,top); test("fancy tall signs, top line",ta,top); test("odd but NOT tall, top line",pl,top); test("   letters b j u v x z",lambda x:x["letter"],top); test("   numbered, not tall",lambda x:x["code"],top)
test("not tall, first word of top line",pl,lambda x:x["top"] and x["first"]); test("not tall, rest of top line",pl,lambda x:x["top"] and not x["first"])
test("all, first word of top line",O,lambda x:x["top"] and x["first"]); test("all, rest of top line",O,lambda x:x["top"] and not x["first"])
test("fancy tall, chance drawn from words with a tall sign",ta,top,lambda x:x["g"]); test("fancy tall, chance drawn from words with p or f shape or fancy",ta,top,lambda x:x["pf"] or x["tall"])
for a,b in ((0,1/3),(1/3,2/3),(2/3,1.01)): test(f"all odd, page part {a:.2f}-{b:.2f}, chance from non-top lines only",O,lambda x:a<=x["pos"]<b,nt); test(f"   not tall, same",pl,lambda x:a<=x["pos"]<b,nt)
test("not tall, last word of line, chance from non-top lines",pl,lambda x:x["last"],nt)
tot=Counter((x["I"],x["L"],x["h"]) for x in W)
for c in "xbjuvz":
    k=Counter((x["I"],x["L"],x["h"]) for x in W if c in x["le"]); print("  ",c,sum(k.values()),"words on",len({x["p"] for x in W if c in x["le"]}),"pages; section/style/scribe",dict(k),"last sign" ,sum(x["w"].endswith(c) for x in W if c in x["le"]))
for h in "12345":
    n=sum(x["h"]==h for x in W); n and print(f"   scribe {h}: not tall {1000*sum(x['plain'] for x in W if x['h']==h)/n:.1f}, fancy tall {1000*sum(x['tall'] for x in W if x['h']==h)/n:.1f} per 1000 of {n}")
