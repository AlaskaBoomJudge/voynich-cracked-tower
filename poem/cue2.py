"""Attack on cue.py: (1) is it line position? (2) does it stay when the poem is re-wrapped? (3) equal size, (4) which pairs, (5) a few common words only? (6) other prose, (7) editor's punctuation"""
from cue import *
def recut(f): return [[(l.split(),0,0,0) for l in open(f"../recut/texts/{f}.txt",encoding="utf8")]]
MA=X[1][1]; AE=X[2][1]
def strat(P,drop=0):
    """tie with shuffles only among words at the same place in line; optional: drop pairs with one of the commonest words"""
    top={w for w,_ in Counter(w for p in P for l in p for w in l[0]).most_common(drop)}; G={}
    for p in P:
        for l in p:
            w=l[0]
            for i in range(len(w)-1):
                if w[i] in top or w[i+1] in top: continue
                G.setdefault((min(i,3),min(len(w)-2-i,3)),[]).append((w[i][-1],w[i+1][0]))
    n=sum(map(len,G.values())); r=random.Random(1); al=[q for g in G.values() for q in g]; m,h=mi(al); N=[]
    for _ in range(20):
        o=[]
        for g in G.values(): y=[b for _,b in g]; r.shuffle(y); o+=[(a,b) for (a,_),b in zip(g,y)]
        N.append(mi(o)[0])
    return 100*(m-np.mean(N))/h
def cutn(P,n):
    o=[];k=0
    for p in P:
        for l in p:
            if k>=n: return [o]
            o.append(l); k+=len(l[0])
    return [o]
print(f"{'':32s} plain | same place in line | without 20 / 100 commonest words | first 9,000 words")
Y=[("Macer (verse)",MA),("Aegidius (verse)",AE),("Turkish hymns (verse)",X[0][1]),("Latin herbal (prose)",X[3][1]),("Pliny or similar, Latin clean",recut("latin_clean")),("Italian clean",recut("italian_clean")),("German clean",recut("german_clean")),("join-only look-alike",recut("seam_ZL_23_1"))]+X[-3:]
for n,P in Y: print(f"{n:32s} {share([(a[-1],b[0]) for p in P for l in p for a,b in zip(l[0],l[0][1:])]):5.1f} | {strat(P):5.1f} | {strat(P,20):5.1f} {strat(P,100):5.1f} | {strat(cutn(P,9000)):5.1f}",flush=True)
W=book(M+"latin_macer_floridus.txt",wrap=45); print("Macer re-wrapped: inside",round(share([(a[-1],b[0]) for p in W for l in p for a,b in zip(l[0],l[0][1:])]),1),"over new line ends",round(share([(a[0][-1][-1],b[0][0][0]) for p in W for a,b in zip(p,p[1:])]),1))
for n,P in(("Macer",MA),("Voynich 2",X[-2][1])):
    p=[(a[-1],b[0]) for q in P for l in q for a,b in zip(l[0],l[0][1:])]; a=Counter(x for x,_ in p);b=Counter(y for _,y in p);N=len(p); z=sorted(((v-a[x]*b[y]/N)/(a[x]*b[y]/N)**.5,x+">"+y,v,round(a[x]*b[y]/N)) for (x,y),v in Counter(p).items()); print(n,"favoured",[(q[1],q[2],q[3]) for q in z[::-1][:8]],"avoided",[(q[1],q[2],q[3]) for q in z[:8]])
c=Counter((a in"aeiouy",b in"aeiouh") for q in MA for l in q for x,y in zip(l[0],l[0][1:]) for a,b in[(x[-1],y[0])]); print("Macer vowel-end/vowel-start table",dict(c))
