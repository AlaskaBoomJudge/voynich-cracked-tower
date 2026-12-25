import sys,glob,os,re,unicodedata,numpy as np
from collections import Counter
from core import *
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),"..","..","data","raw")+"/"
def words(f):
    t=open(R+f,encoding="utf8",errors="replace").read()
    if f.endswith(".tess"): t=re.sub(r"<[^>]*>"," ",t)
    if "bibleLatin" in f: t=t[3000:]
    t=re.sub(r"(\w)[-¬]\s*\n\s*(\w)",r"\1\2",t).lower(); t=re.sub(r"<[^>]*>|\[|\]"," ",t)
    return [w for w in re.findall(r"[^\W\d_]+",t) if len(w)<25]
M="medieval_books/"; _c={}
def bk(n):
    if n not in _c: _c[n]=words(FILES[n])
    return _c[n]
FILES=dict(bible="voynich2vec/bibleLatin.txt",scot=M+"latin_michael_scot_liber_introductorius.txt",herbal=M+"latin_herbarium_egerton747.txt",platearius=M+"latin_platearius_practica.txt",torrella=M+"latin_torrella_imaginibus_astrologicis.txt",bacon=M+"latin_bacon_secretum_secretorum.txt",
 lapidario=M+"castilian_lapidario_alfonso_x.txt",astronomia=M+"castilian_libros_saber_astronomia.txt",picatrix=M+"castilian_picatrix.txt",lilio=M+"castilian_lilio_medicina_gordonio.txt",chirino=M+"castilian_chirino_espejo_menor_dano_medicina.txt",sevillana=M+"castilian_sevillana_medicina.txt",tratados=M+"castilian_medicina_tratados_menores.txt",
 macer1518=M+"castilian_macer_herbolario_1518.txt",macerms=M+"castilian_macer_herbolario_ms.txt",crescenzi=M+"italianmed_crescenzi_libro_sesto_orti_erbe_volgarizzamento.txt",colori=M+"italianmed_libro_dei_colori_sec15.txt",korkutD="old_turkish/turkish_dede_korkut_dresden.txt",korkutV="old_turkish/turkish_dede_korkut_vatican.txt",pliny="rt2026/data__voynich-units__herbal__pliny_the_elder.naturalis_historia.part.5.books_21-25.tess")
# (book, from, to) as shares of the book
SUBJ={ # one book or one workshop/translator, two subjects
 "Bible law v psalms":(("bible",.09,.15),("bible",.455,.505)),"Bible kings v gospels":(("bible",.29,.37),("bible",.79,.86)),"Bible proverbs v law":(("bible",.09,.15),("bible",.585,.605)),
 "Scot early v late":(("scot",0,.35),("scot",.65,1)),"Alfonso stones v stars":(("lapidario",0,1),("astronomia",.03,.25)),"Alfonso star list v instruments":(("astronomia",.03,.15),("astronomia",.5,.8)),
 "Alfonso stones v magic":(("lapidario",0,.6),("picatrix",0,1)),"Lilio early v late":(("lilio",.03,.2),("lilio",.7,.9))}
ONE={k:(k,a,b) for k,a,b in(("herbal",.02,.98),("lapidario",0,.5),("lilio",.1,.3),("crescenzi",0,1),("macer1518",.03,1),("chirino",0,1),("pliny",0,1),("platearius",0,1))}
NAT={"Macer print v manuscript":("macer1518","macerms"),"Korkut Dresden v Vatican":("korkutD","korkutV")}
def span(s,rng,lens):
    """one stretch of running text a sheet, spread at random over the section, never overlapping"""
    b=bk(s[0]); a,z=int(s[1]*len(b)),int(s[2]*len(b)); n=len(lens); assert sum(lens)<=z-a,(s,z-a)
    slack=z-a-sum(lens); g=np.sort(rng.integers(0,slack+1,n)); o=[];off=a
    for i,l in enumerate(lens): p=a+g[i]+sum(lens[:i]); o.append(b[p:p+l])
    return o
def rules(rng,k=5):
    """a dialect / scribal habit: k regular letter changes, applied to every word"""
    pool=[(r"u","v"),(r"m$","n"),(r"ae","e"),(r"^h",""),(r"e$","i"),(r"qu","k"),(r"c(?=[aou])","k"),(r"i(?=[aeou])","y"),(r"o$","u"),(r"ss","s"),(r"^i","j"),(r"t(?=i)","c"),(r"s$","z"),(r"l","ll"),(r"e(?=[nr])","a"),(r"f","ff")]
    r=[pool[i] for i in rng.permutation(len(pool))[:k]]
    def g(w):
        for a,b in r: w=re.sub(a,b,w)
        return w or "h"
    return g
