"""broken words: power and looser gluing in the Voynich; excess with range"""
import sys; sys.path.insert(0,"..")
import random,numpy as np
from collections import Counter
from voy import build
rr=random.Random(0)
def go(code,s,strip,minc=2):
    o,_=build(code,s); c=Counter(w for x in o for d in x["lines"] for w in d["words"][1:-1]); E=[[(a["words"][-1],b["words"][0]) for a,b in zip(x["lines"],x["lines"][1:]) if not a["end"] and not a["draw"] and not b["draw"]] for x in o]
    def hit(a,b):
        if c[a+b]>=minc: return 1
        if strip:
            A=[a]+([a[:-1],a[:-1]+"r",a[:-1]+"iin"] if a[-1:]=="m" else []); B=[b]+([b[1:]] if b[:1] in "ydsoq" and len(b)>2 else [])
            return int(any(c[x+y]>=minc for x in A for y in B if x+y))
        return 0
    n=sum(map(len,E)); s0=sum(hit(a,b) for e in E for a,b in e); z=[]
    for _ in range(200):
        t=0
        for e in E:
            b=[y for _,y in e]; rr.shuffle(b); t+=sum(hit(x,y) for (x,_),y in zip(e,b))
        z.append(t)
    # power: split a share of mid-line words artificially: add q*n true halves of known words -> coverage of vocabulary
    tok=sum(c.values()); cov=sum(v for k,v in c.items() if v>=3 and len(k)>=4)/sum(v for k,v in c.items() if len(k)>=4)
    print(code,"scribe",s,"loose" if strip else "strict","ends",n,"found %d (%.2f%%) luck %.1f (%.2f%%) top 95%% of excess about %.2f%% of ends; a true split is caught about %.0f%%"%(s0,100*s0/n,np.mean(z),100*np.mean(z)/n,100*(s0+1.96*max(s0,1)**.5+1-np.mean(z))/n,100*cov),flush=True)
for code in("ZL","IT"):
    for s in("3","2","1"):
        for st in(0,1): go(code,s,st)
