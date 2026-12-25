"""Does the verse herbal match the Voynich's OTHER oddities? Same measures as handmade/order.py: pieces of the volunteers' lengths, seen / luck."""
import sys,re; sys.path.insert(0,"handmade")
s=open("handmade/order.py",encoding="utf8").read().split("X={")[0].replace("os.path.abspath(__file__)","os.path.abspath('handmade/order.py')"); exec(s)
B=lambda f:[w for l in open("data/raw/"+f,encoding="utf8") if (w:=re.findall(r"[^\W\d_]+",l.lower()))]
X={"Macer (verse)":B("medieval_books/latin_macer_floridus.txt"),"Aegidius (verse)":B("medieval_books/latin_aegidius_corboliensis_medicaminum.txt"),"Turkish hymns (verse)":B("old_turkish/turkish_yunus_emre_ilahiler.txt"),"Latin herbal (prose)":B("medieval_books/latin_platearius_practica.txt"),"Latin (recut)":rd("texts/latin_clean"),"Voynich ZL 2+3":rd("texts/voynich_ZL_23"),"Voynich ZL 1":rd("texts/voynich_ZL_1"),"join-only look-alike":rd("texts/seam_ZL_23_1")}
print(f"{'seen / luck':24s} same pair back | doubled | 2 apart | 3-5 apart | 15-30 apart || once-only share of kinds, 100 commonest cover")
for n,L in X.items():
    r,a,b,t=go(cut(L,3,7),K=40); w=[x for l in L for x in l][:4900]; c=collections.Counter(w); print(f"{n:24s} {r[0]:.2f} [{a[0]:.2f}-{b[0]:.2f}] | "+" | ".join(f"{x:.2f}" for x in r[1:5])+f" || {sum(v==1 for v in c.values())/len(c):.2f} {sum(v for _,v in c.most_common(100))/len(w):.2f}",flush=True)
