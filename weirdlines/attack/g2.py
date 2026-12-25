from own import *
def share(W,k=3):
    D=defaultdict(set)
    for i,x in enumerate(W):
        for a in range(len(x)-k+1):
            t=tuple(x[a:a+k])
            if "?" not in "".join(t): D[t].add(i)
    return len(set().union(*[v for v in D.values() if len(v)>1],set()))
L=load("ZL"); n=1300; X=[x["w"] for x in L]
print("LATER 1,300 lines each. Voynich, stretches from line 0,400..:",[share(X[a:a+n]) for a in range(0,len(X)-n,400)])
for fn in["recut/texts/latin_clean.txt","data/raw/latin_verse/ovid_metamorphoses1_2.txt","data/raw/latin_verse/vergil_georgics.txt","data/raw/medieval_books/latin_michael_scot_liber_introductorius.txt","data/raw/medieval_books/latin_torrella_imaginibus_astrologicis.txt","data/raw/medieval_books/latin_herbarium_egerton747.txt","data/raw/medieval_books/castilian_medicina_tratados_menores.txt"]:
    t=re.findall(r"[^\W\d_]+",open(fn,encoding="utf8",errors="replace").read().lower()); W=[];k=0
    for x in X[:n]: W.append(t[k:k+len(x)]); k+=len(x)
    print(fn.split("/")[-1],len(t),share(W))
