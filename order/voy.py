"""Parts 4 and 5 on the Voynich. Measure fixed on the books: threes + path (best on the true order)."""
from lib import *
G=groups(); r=random.Random(3); KIND="threes"
name=lambda sh,ps:"|".join(sorted({str(key(n)[0]) for n,_ in ps},key=int))
for g,s in G.items():
    ks=list(s); nm=[name(k,s[k]) for k in ks]; U=[s[k] for k in ks]; n=len(ks)
    f=lambda q:matrix([[l for _,p in x for j,l in enumerate(p) if q is None or j%2==q] for x in U],KIND)
    A,B,C=f(None),f(0),f(1); p=path(A); b,c=path(B),path(C); t=tau(b,c); e=near(b,c)
    z=[(tau(x,y),near(x,y)) for x,y in((r.sample(range(n),n),r.sample(range(n),n)) for _ in range(20000))]
    print(f"\n== {g}, {n} sheets\n found order: {'  '.join(nm[i] for i in p)}\n halves agree: tau {t:.2f} (chance as good {np.mean([x[0]>=t-1e-9 for x in z]):.3f}), neighbors {e:.2f} ({np.mean([x[1]>=e-1e-9 for x in z]):.3f})\n odd lines  {'  '.join(nm[i] for i in b)}\n even lines {'  '.join(nm[i] for i in c)}")
    P=list(itertools.permutations(range(n))) if n<=7 else [r.sample(range(n),n) for _ in range(20000)]
    L=np.array([sum(S_ for S_ in A[list(q[:-1]),list(q[1:])]) for q in P])
    def rate(lab,q):
        v=A[q[:-1],q[1:]].sum(); print(f"   {lab:42s} link {v/(n-1):+.3f}; as good or better by chance {np.mean(L>=v-1e-9):.3f}")
    rate("bound, outer sheet first",list(range(n)))
    O={"bathing, scribe 2":{"Layfield-Davis best (made from text)":"77|82 78|81 75|84 76|83 79|80","De Maio (blog)":"79|80 75|84 78|81 76|83 77|82"},"stars, scribe 3":{"Layfield-Davis best (made from text)":"105|114 104|115 106|113 107|112 108|111 103|116","De Maio (blog), chains joined":"108|111 103|116 104|115 106|113 107|112 105|114"}}.get(g,{})
    for lab,q in O.items(): rate(lab,[nm.index(x) for x in q.split()])
    if g.startswith("bath"):
        N=dict((x,i) for i,x in enumerate(nm)); 
# physical links, page to page
print("\n== links from the drawings and the skin, page to page (threes): place of the true partner among all pages of its group on other sheets")
for g,L in {"bathing, scribe 2":[("f78v","f81r"),("f76v","f83r")],"stars, scribe 3":[("f115v","f116r"),("f113v","f115r"),("f106v","f104r")],"plants B, scribe 2":[("f33v","f40r")]}.items():
    P=[(k,n,l) for k,ps in G[g].items() for n,l in ps]; S=matrix([l for _,_,l in P],KIND); ix={n:i for i,(_,n,_) in enumerate(P)}
    for a,b in L:
        if a not in ix or b not in ix: print("  missing",a,b); continue
        o=[j for j in range(len(P)) if j!=ix[a]]; print(f"  {g}: {a}-{b} likeness {S[ix[a],ix[b]]:+.3f}, rank {1+sum(S[ix[a],j]>S[ix[a],ix[b]] for j in o)} of {len(o)}")
print("\n== whole sheets, vellum-flaw links (Pelling), plants A and B together, style taken off")
