"""st_run.py part : dev, devctl, exam, hard, ctl, voy, ladder, small. Output st_<part>.jsonl"""
from st_lib import *
DEV="latin_platearius_practica latin_torrella_imaginibus_astrologicis classic_columella castilian_chirino_espejo_menor_dano_medicina castilian_picatrix italianmed_libro_dei_colori_sec15 german_F120 gospel_Spanish".split()
EXAM="latin_michael_scot_liber_introductorius latin_bacon_secretum_secretorum latin_herbarium_egerton747 latin_aegidius_corboliensis_medicaminum classic_celsus classic_livy classic_jerome castilian_libros_saber_astronomia castilian_lapidario_alfonso_x castilian_lilio_medicina_gordonio castilian_sevillana_medicina castilian_compendio_medicina_gomez_salamanca italianmed_crescenzi_libro_sesto_orti_erbe_volgarizzamento italianmed_ricettario_galante_sec16 italianmed_spezi_due_trattati_uccelli german_F116 german_F137 german_F112 german_F065 gospel_Italian gospel_English gospel_Turkish gospel_Hebrew messy_vienna4135 french_412 dutch_herne".split()
HARD="latin_michael_scot_liber_introductorius latin_herbarium_egerton747 classic_livy castilian_libros_saber_astronomia castilian_sevillana_medicina italianmed_crescenzi_libro_sesto_orti_erbe_volgarizzamento german_F116".split()
LAD="latin_herbarium_egerton747 classic_livy classic_jerome castilian_lapidario_alfonso_x castilian_lilio_medicina_gordonio castilian_sevillana_medicina".split()
EV=["latin_michael_scot_liber_introductorius latin_herbarium_egerton747 latin_bacon_secretum_secretorum latin_torrella_imaginibus_astrologicis latin_platearius_practica".split(),"castilian_libros_saber_astronomia castilian_lapidario_alfonso_x castilian_sevillana_medicina castilian_chirino_espejo_menor_dano_medicina castilian_medicina_tratados_menores".split()]
tup=lambda k:[tuple(x) for x in tx()[k]]
def controls(nm,ns,nb,nc,s0=0):
    o=[]
    for e in("ZL","IT"):
        L=stretch(e,nm); o+=[(f"{nm}|{e}|shuffled {i}",pages(shufl(L,i)),(),None) for i in range(s0,s0+ns)]+[(f"{nm}|{e}|join+place {i}",pages(seambk(L,i)),(),None) for i in range(s0,s0+nb)]
    C=copyb(SZ[nm]); return o+[(f"{nm}|-|copy-change {i}",s,(),None) for i,s in enumerate(C)][:nc]
def sames(k): return [g for g in guidelist() if TONGUE(g)==TONGUE(k)]
def part(p):
    if p in("dev","exam"): return [(f"{n}|{k}",cut(tup(k),SZ[n]),(k,),None) for k in(DEV if p=="dev" else EXAM) for n in SZ]
    if p=="devctl": return [x for n in SZ for x in controls(n,1,2,2,100)]
    if p=="ctl": return [x for n in SZ for x in controls(n,3,7,99)]
    if p=="hard": return [(f"{n}|{k}|{h}",f(cut(tup(k),SZ[n])),(k,),sames(k)) for k in HARD for n in SZ for h,f in(("2 spellings",lambda s:split(s,300,2)),("3 spellings",lambda s:split(s,300,3)),("abbreviated",abbr))]
    if p=="voy": return [(f"{n}|{e}|VOYNICH",pages(stretch(e,n)),(),None) for n in SZ for e in VL]
    if p=="mix": return [(f"{n}|{e}|page mix {i}",pagemix(e,size(stretch(e,n)),i),(),None) for n in SZ for j,e in enumerate(VL) for i in range(5*j,5*j+5)]
    if p=="ladder":
        o=[]
        for k in LAD:
            for n in(4000,7000,10000,15000,20000,40000,80000):
                if n<=size(tup(k)):
                    for h,f in(("clean",lambda s:s),("2 spellings",lambda s:split(s,300,2)),("abbreviated",abbr)): o.append((f"{n}|{k}|{h}",f(cut(tup(k),n)),(k,),["Latin all" if TONGUE(k)=="Latin" else "Castilian all"]))
        return o
    if p=="even":
        o=[]
        for bs in EV:
            for n in SZ:
                m=SZ[n]
                for i in range(5):
                    ch=[]; q=m//500+1
                    for a,b in enumerate(bs): w=[x for _,z in tup(b) for x in z][5000*i%max(1,size(tup(b))-5000):]; ch+=[(f"{b}{j}",w[j*500:j*500+500]) for j in range(a,q,5)]
                    ch.sort(key=lambda x:0); o.append((f"{n}|five books mixed {TONGUE(bs[0])} {i}",cut(ch,m),tuple(bs),sames(bs[0])[:2])); o.append((f"{n}|one book {bs[i]}",cut(tup(bs[i]),m),tuple(bs),sames(bs[i])[:2]))
        return o
if __name__=="__main__":
    p=sys.argv[1]; run(part(p),os.path.join(OUTD,f"st_{p}.jsonl"))
