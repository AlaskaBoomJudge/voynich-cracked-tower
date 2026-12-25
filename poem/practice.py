from four import *
M="medieval_books/"
def lat(f): return [[(([re.sub(r"[^a-z]","",x) or "x" for x in l[0]]),0,0,0) for l in p] for p in book(f)]
RH={"Archpoet songs (rhymed)":lat(V+"archpoet_songs.txt"),"hymns (rhymed)":lat(V+"hymns.txt"),"In taberna (rhymed)":book(V+"carmina_burana_songs.txt",n=26),"Yunus Emre (rhymed)":book("old_turkish/turkish_yunus_emre_ilahiler.txt")}
UN={"Vergil":lat(V+"vergil_georgics.txt"),"Ovid":lat(V+"ovid_metamorphoses1_2.txt"),"Macer":book(M+"latin_macer_floridus.txt"),"Aegidius":book(M+"latin_aegidius_corboliensis_medicaminum.txt")}
PR={"Platearius prose":book(M+"latin_platearius_practica.txt",wrap=55),"Baths prose":book(M+"italianmed_bagni_di_pozzuoli_trattato_napoletano_sec15.txt",wrap=55)}
def rewrap(P,n=60):
    w=[x for p in P for l in p for x in l[0]]; return [[(w[i:i+9],0,0,0) for i in range(0,len(w),9)]]
if __name__=="__main__":
    print("A line-end pairing: z, (which of 8), two-way spelling z | A2 re-wrapped, best z over distances 1-15 (at)")
    for n,P in {**RH,**UN,**PR}.items():
        z,i=rhyme(P); z2,_=rhyme(P,two=True); q=inner(rewrap(P)); print(f"{n:26s} lines {sum(map(len,P)):5d}: {z:5.1f} ({i}) {z2:5.1f} | {q[1:].max():5.1f} (at {q[1:].argmax()+2}); next word {q[0]:.1f}",flush=True)
    print("B share of the tie explained by two groups")
    for n,P in {**UN,**PR,"Yunus Emre":RH["Yunus Emre (rhymed)"]}.items(): s,a,b,S=groups(P); print(f"{n:20s} {s:.2f} ends {a} starts {b} rows {S.round(2).tolist()}",flush=True)
    vp={"1":voy("zl/ZL3b-n.txt","1"),"23":voy("zl/ZL3b-n.txt","23")}
    for h in vp:
        src=[x for l in open(f"../recut/texts/seam_ZL_{h}_1.txt",encoding="utf8") for x in l.split()]; print("C scribe",h,"join-only text in real line lengths; own line z (next line z)")
        for st in(0,1,.5,.2): r=[key(plant(vp[h],src,st),100)[0] for _ in range(10)]; print("  strength",st," ".join(f"{a:.1f}({b:.1f})" for a,b in r),flush=True)
    for h in vp:
        cols=[[l[0][0] for l in p if not l[1]] for p in vp[h]]; vw=[w for w,_ in Counter(x for p in vp[h] for l in p for x in l[0]).most_common()]; print("D scribe",h,"column length",sum(map(len,cols)))
        for n,f in(("Latin","latin_clean"),("Italian","italian_clean"),("German","german_clean")):
            t=[x for l in open(f"../recut/texts/{f}.txt",encoding="utf8") for x in l.split()]; print("  ",n,"word for word",column(hide(cols,t,vw)).round(1),"word per letter",column(hide(cols,t,vw,True)).round(1),"shuffled",column(hide(cols,[t[i] for i in rng.permutation(len(t))],vw)).round(1),flush=True)
