from prof import *
r=random.Random(11); T={}; WL=[len(w) for w in fl(V)]
def joined(w,p): 
    o=[]; g=False
    for x in w:
        if g: o[-1]+=x
        else: o.append(x)
        g=r.random()<p
    return o
def cuts(w,p): return [y for x in w for y in ((lambda k:(x[:k],x[k:]))(r.randrange(1,len(x))) if len(x)>1 and r.random()<p else (x,))]
def respace(w):
    s="".join(w); o=[]; i=0
    while i<len(s): k=r.choice(WL); o.append(s[i:i+k]); i+=k
    return o
B={"egerton":fl(lines_(latin(HID["latin"][0],46000))),"platearius":fl(lines_(latin(HID["latin"][2],46000))),"paris_french":[w for _,w in bare(real_("Paris"))] if 0 else None}
from costlib import real
B["paris_french"]=[w for _,w in bare(real("Paris"))]
for n,w in B.items():
    print(n,len(w)); T[n+"_true"]=eights(w[:21700]); T[n+"_half_joined"]=eights(joined(w,.5)[:21700]); T[n+"_random_spaces"]=eights(respace(w)[:21700]); T[n+"_cut30_join30"]=eights(joined(cuts(w,.3),.3)[:21700])
profile(T,"j4.txt")
