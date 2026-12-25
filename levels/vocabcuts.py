import re as _r; src=open("levels/vocab.py",encoding="utf8").read(); exec(src.split("R=[]")[0]); T={}
lv=open("levels/levels.py",encoding="utf8").read(); exec("def edges"+lv.split("def edges")[1].split("LV=[")[0])
T["VOYNICH B"]=[w for nn,L in PG if (meta.get(nn) or {}).get("L")=="B" for l in L for w in l[0]]; T["VOYNICH A"]=[w for nn,L in PG if (meta.get(nn) or {}).get("L")=="A" for l in L for w in l[0]]
for k,p in(("Latin medicine","latin_platearius_practica"),("Latin stars","latin_michael_scot_liber_introductorius"),("Castilian stones","castilian_lapidario_alfonso_x"),("Castilian medicine","castilian_sevillana_medicina"),("Italian herbs","italianmed_crescenzi_libro_sesto_orti_erbe_volgarizzamento")): T[k]=norm(open(B+p+".txt",encoding="utf8",errors="ignore").read())
T["Old Turkish"]=norm(open("data/raw/old_turkish/turkish_dede_korkut_dresden.txt",encoding="utf8",errors="ignore").read()); T["German"]=norm(open("data/raw/rt2026/lm_german.txt",encoding="utf8",errors="ignore").read())
b=T["VOYNICH B"]; s=" ".join(b)+" "; ch={}
for i in range(2,len(s)): ch.setdefault(s[i-2:i],[]).append(s[i])
o=list(s[:2]); k=0
while k<n+5: c=ch["".join(o[-2:])]; x=c[rng.integers(len(c))]; o.append(x); k+=x==" "
T["FAKE letter chain"]="".join(o).split()
for m in(n,11300):
    print(f"\ndifferent units in {m} words\n{'':20s}  whole  no-front  no-back  middles  fronts  backs | top ten cover %: whole, middles, fronts, backs")
    for t,w in T.items():
        if len(w)<m: continue
        w=w[:m]; e=edges(w); p=[e[x] for x in w]; U=[w,[x[1]+x[2] for x in p],[x[0]+x[1] for x in p],[x[1] for x in p],[x[0] for x in p],[x[2] for x in p]]; tt=[100*sum(v for _,v in Counter(u).most_common(10))/m for u in U]
        print(f"{t:20s}"+"".join(f"{len(set(u)):9d}" for u in U)+"  | "+" ".join(f"{tt[i]:4.0f}" for i in(0,3,4,5)),flush=True)
