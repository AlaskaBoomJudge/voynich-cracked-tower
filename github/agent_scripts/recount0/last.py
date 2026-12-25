import random, collections
from base import *
print("bare k/t after a drawing:")
for n in VF:
    for l in paras(n):
        for s in l["segs"][1:]:
            if s[0] and s[0][0] in "kt": print("  ",n,l["page"],l.get("H"),l["segs"])
# e count, identical neighbours kept / left out
src=open("i394.py",encoding="utf-8").read().split("for n in VF:")[0]; exec(src)
def st(P,g,same):
    a=n=0
    for L in P:
        for l in L:
            for x,y in zip(l,l[1:]):
                if x and y and (same or x!=y):
                    p,q=g(x),g(y)
                    if p is not None and q is not None: a+=p==q;n+=1
    return a/n
for n in VF:
    P=pages(paras(n))
    for k in ("tall letter","e count after it"):
        for same in (True,False):
            o=st(P,FV[k],same); N=[st(sh(P),FV[k],same) for _ in range(20)]; print(n,k,"identical kept" if same else "identical out",round(o,3),"excess",round(o-sum(N)/20,3))
# page-own words dealt over the whole hand
src=open("p39.py",encoding="utf-8").read().split("sizes=None")[0]; exec(src)
for n in VF:
    D_=collections.OrderedDict();g=[]
    for l in paras(n):
        if l.get("I")=="H":
            if l["page"] not in D_: g.append(l.get("H"))
            D_.setdefault(l["page"],[]).extend(w for w in flat(l) if w)
    P=list(D_.values()); rep(n+" herbal, dealt over the hand",P,g,(("exact",None),("core",core)))
    # own v rest of whole book
    allw=collections.Counter(w for l in paras(n) for w in flat(l) if w); c=[collections.Counter(p) for p in P]
    x=[(w,k) for q in c for w,k in q.items() if k>1 and allw[w]==k]; print(n,"twice+ on a page and nowhere else in the book",len(x),"on",len(P),"pages",x)
