"""Does any guide hold passages of the hidden text? Share of the hidden text's 6-word runs that also stand in each same-tongue book; plus what the hidden pieces look like."""
from st_run import *
B=[k for k in tx()]
def runs(W,n=6): return {tuple(W[i:i+n]) for i in range(len(W)-n+1)}
flat=lambda s:[w for _,x in s for w in x]
R={k:runs(flat(tx()[k])) for k in B}
for k in DEV+EXAM:
    W=flat(cut(tup(k),9907)); h=runs(W); v=sorted(((100*len(h&R[b])/len(h),b) for b in B if b!=k and TONGUE(b)==TONGUE(k)),reverse=True)[:2]
    c=collections.Counter(W); print(f"{k:58s} distinct runs {100*len(h)/len(W):.0f}%  words 20+ {sum(x>=20 for x in c.values()):3d}  top100 cover {100*sum(x for _,x in c.most_common(100))/len(W):.0f}% shared: {[(round(a,2),b) for a,b in v]}")
for e in VL:
    for n in SZ:
        W=flat(pages(stretch(e,n))); c=collections.Counter(W); print("VOY",e,n,len(W),"words 20+",sum(x>=20 for x in c.values()),"top100 cover",round(100*sum(x for _,x in c.most_common(100))/len(W)))
for k in("castilian_libros_saber_astronomia","castilian_picatrix"): print(k," ".join(flat(tup(k))[3000:3080]))
