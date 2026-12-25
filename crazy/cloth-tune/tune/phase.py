"""AFTER the main score (made because scribe 2 gave p about 0.01). A doubled word, qokedy qokedy, read from two starting points gives two stretches with one repeat pattern
and every sign different, with no tune in it. Here a pair only counts if at least 2 signs of one stretch are absent from the other. Same chances."""
import sys;import tune;from tune import *;import tunes
_iso=tune.iso
def strict(x,pg,L,rep=3):
    I,J=_iso(x,pg,L,rep)
    if not len(I): return I,J
    A=x[I[:,None]+np.arange(L)];B=x[J[:,None]+np.arange(L)]
    new=np.zeros(len(I),int)
    for b in range(L):
        first=np.ones(len(I),bool)
        for a in range(b): first&=B[:,a]!=B[:,b]
        new+=first&(A!=B[:,b:b+1]).all(1)
    g=new>=2;return I[g],J[g]
def plain(x,pg,L,rep=3):
    I,J=strict(x,pg,L,rep)
    if not len(I): return I,J
    y=x.astype(np.int64);b=y[:-1]*64+y[1:];W=b[I[:,None]+np.arange(L-1)];s=np.sort(W,1);g=(s[:,1:]!=s[:,:-1]).all(1);return I[g],J[g]
def look(h):
    P=load.voy("ZL",h);c=codes(P);inv={v:k for k,v in c.items()};x,pg=enc(P,1,c)
    for L in(9,12):
        I,J=_iso(x,pg,L);a,b=strict(x,pg,L);print(f"scribe {h}, {L} signs, runs as one: pairs {len(I)}, left when 2 new signs are asked {len(a)}")
        from collections import Counter
        C=Counter(tuple(sorted(("".join(inv[k] for k in x[i:i+L]),"".join(inv[k] for k in x[j:j+L])))) for i,j in zip(I,J));print("  commonest:",C.most_common(6))
        C=Counter(tuple(sorted(("".join(inv[k] for k in x[i:i+L]),"".join(inv[k] for k in x[j:j+L])))) for i,j in zip(a,b));print("  commonest left:",C.most_common(6))
def doubled(P,share,r):
    """a middle word becomes a copy of the word before it, with this chance"""
    return [{**p,"lines":[[l[k-1] if 1<k<len(l)-1 and r.random()<share else w for k,w in enumerate(l)] for l in p["lines"]]} for p in P]
def out(n,o): print(f"{n}: z {o['z']:.2f} p {o['p']:.4f} {o['where']} seen {o['seen']} {o['ratio']:.3f} x"+(f", sheets {o['sheets']:.2f}\n   {o['all']}" if "all" in o else ""),flush=True)
if __name__=="__main__":
    for h in "123": look(h)
    r=random.Random(5);V=load.voy("ZL","3");D={q:doubled(load.swapped(V,r),q,r) for q in(.02,.04)}
    n=k=0
    for f in(V,load.swapped(V,r)): print("share of words the same as the word before:",round(np.mean([a==b for p in f for l in p["lines"] for a,b in zip(l,l[1:])]),4))
    for q in D: out(f"MAIN SCORE, scribe 3 habit fake, {q:.0%} more doubled words",run(D[q],200))
    for name,fn in(("2 new signs and no pair twice",plain),):
        tune.iso=fn;print("\nSCORE WITH",name)
        for q in D: out(f"scribe 3 habit fake, {q:.0%} more doubled words",run(D[q],200))
        for q in(.05,.1,.2): out(f"scribe 1 fake with {q:.0%} tune",run(tunes.mixed(load.text("recut/texts/seam_ZL_1_1.txt"),q,r),200)); out(f"scribe 3 habit fake with {q:.0%} tune",run(tunes.mixed(load.swapped(V,r),q,r),200))
        out("tunes real, moved",run(tunes.pages("real, moved",600,r),200))
        for h in("3","2","1"):
            for f in("ZL","IT"): out(f"Voynich {f} scribe {h}",run(load.voy(f,h),200,3,True))
