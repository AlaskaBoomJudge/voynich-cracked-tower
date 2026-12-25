"""Do endings cue the next word more in verse than in prose? share of the next first sign settled by the last sign, luck removed by reshuffling within line-pools."""
from run import *
from collections import Counter
from math import log2
def mi(p):
    n=len(p); a=Counter(x for x,_ in p); b=Counter(y for _,y in p); return sum(v/n*log2(v*n/a[x]/b[y]) for (x,y),v in Counter(p).items()),-sum(v/n*log2(v/n) for v in b.values())
def share(p,seed=1):
    r=random.Random(seed); m,h=mi(p); N=[]
    for _ in range(20): y=[q for _,q in p]; r.shuffle(y); N.append(mi([(x,q) for (x,_),q in zip(p,y)])[0])
    return 100*(m-np.mean(N))/h
M="medieval_books/"
X=[("Turkish hymns (verse)",book("old_turkish/turkish_yunus_emre_ilahiler.txt")),("Macer herbal (verse)",book(M+"latin_macer_floridus.txt")),("Aegidius (verse)",book(M+"latin_aegidius_corboliensis_medicaminum.txt")),("Latin herbal (prose)",book(M+"latin_platearius_practica.txt",wrap=55)),("Italian baths (prose)",book(M+"italianmed_bagni_di_pozzuoli_trattato_napoletano_sec15.txt",wrap=55)),("Dede Korkut (prose, some verse)",book("old_turkish/turkish_dede_korkut_dresden.txt",wrap=50))]+[(f"Voynich scribe {s}",voy("zl/ZL3b-n.txt",s)) for s in "123"]
print("last sign -> next first sign, % settled: inside lines | over line ends")
for n,P in X:
    i=[(a[-1],b[0]) for p in P for l in p for a,b in zip(l[0],l[0][1:])]; e=[(a[0][-1][-1],b[0][0][0]) for p in P for a,b in zip(p,p[1:]) if not a[2]]
    print(f"{n:34s} {share(i):5.1f} ({len(i)} pairs) | {share(e):5.1f} ({len(e)})")
