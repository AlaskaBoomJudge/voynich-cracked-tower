"""The Voynich against medieval medical, herbal and astrology books. Rule: FUZZY_PROTOCOL.md. Usage: medvoy.py workers guide [guide...]"""
from mixvoy import *
MB=os.path.join("..","data","raw","medieval_books")
ROM=re.compile(r"^(?=.)x{0,3}(ix|iv|v?i{0,3}j?)$")
def book(f):
    t=open(os.path.join(MB,f+".txt"),encoding="utf-8",errors="replace").read().lower().replace("&"," e "); t=re.sub(r"[-¬]\s*\n\s*","",t); o=[]
    for i,x in enumerate(re.split(r"\n\s*\n|¶",t)):
        x=" ".join(w for w in re.sub(r"\[[^\]]*\d[^\]]*\]"," ",x).split() if not(len(q:=re.sub(r"[^a-z]","",w))>1 and q!="vi" and ROM.match(q))); w=norm(x)
        if w: o.append((f"{f} {i}",w))
    return o
def lang(p): return {os.path.basename(f)[:-4]:book(os.path.basename(f)[:-4]) for f in sorted(glob.glob(os.path.join(MB,p+"*.txt"))) if "fisiognomia" not in f}
size=lambda s:sum(len(x) for _,x in s)
HID={"latin":["latin_herbarium_egerton747","latin_michael_scot_liber_introductorius","latin_platearius_practica","latin_torrella_imaginibus_astrologicis","latin_bacon_secretum_secretorum"],"castilian":["castilian_chirino_espejo_menor_dano_medicina","castilian_lapidario_alfonso_x","castilian_lilio_medicina_gordonio","castilian_sevillana_medicina","castilian_picatrix"],"italianmed":["italianmed_crescenzi_libro_sesto_orti_erbe_volgarizzamento","italianmed_libro_dei_colori_sec15"]}
if __name__=="__main__":
    with Pool(int(sys.argv[1])) as p:
        for g in sys.argv[2:]:
            l={"LM":"latin","LA":"latin","CA":"castilian","IT":"italianmed"}[g]; B=lang(l); ex=(pl()+P("celsus*.tess")+ISI()+P("columella*.tess")+P("exam/livy*.tess")+P("exam/jerome*.tess")) if g=="LA" else []
            mk=lambda h:S([x for a,v in B.items() if a!=h for x in v]+ex,220); G=mk(""); V1=vtext("ZL","1"); n1=size(V1); print(f"\n== guide {g}: {len(B)} books, {G.n:,} words | scribe 1 has {n1} words | commonest: {' '.join(G.names[:25])}",flush=True)
            for h in HID[l]: row("hidden "+h.split("_",1)[1][:20],cut(B[h],21700),mk(h),p,True)
            row("same, scribe 1 size",cut(B[HID[l][0]],n1),mk(HID[l][0]),p,True)
            for e in("ZL","IT"): row(f"Voynich {e} 23",vtext(e,"23"),G,p)
            for e in("ZL","IT"): row(f"Voynich {e} scribe 1",vtext(e,"1"),G,p)
            for o in HID:
                if o!=l: row("wrong: "+HID[o][0].split("_")[0]+" "+HID[o][0].split("_")[1],cut(book(HID[o][0]),21700),G,p)
            row("wrong: German gospels",gospel("German",21700),G,p)
            for e,i in(("ZL",1),("ZL",2),("IT",1)): row(f"seam book {i} ({e})",vtext(e,"23",i),G,p)
            for i in(1,2): row(f"self-copying {i}",made(f"data__controls__selfcitation__selfcite_seed{i}.txt",20000),G,p)
