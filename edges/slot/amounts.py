"""Extra, real books only: are written amounts spread about once per recipe? (numerals, then measures, as fixed families)"""
import lib; from fakes import *
num=lambda w:bool(re.fullmatch(r"\d+|[ivxlcj]{2,}|[ivxj]",w)) and w not in("i","mi","di","vi","ci","li","il")
unit=lambda w:bool(re.fullmatch(r"lot|loth?|lott|pfunt|pfund|libr[ae]?|libre|lib|onci?[ae]|onze|onz[ae]|oncie|once|onde|dram\w+|quart\w*|scrup\w+|mezz[oa]|uncia\w*|selibra\w*|sextari\w*|cyath\w*|scripul\w*|drachm\w*|manipul\w*",w))
lib.FIX={"numerals":num,"measures":unit,"either":lambda w:num(w) or unit(w),"none":lambda w:False}
B=dict(BOOKS)
for k in "corema_b4 corema_gr1 corema_ka1 corema_w1 corema_w4 corema_wo4 apicius frati colori galante guerrini trotula egerton_herbs".split():
    r=lib.run(lay(B[k]()),True,K=400); print(f"{k:14s} n {r['n']:3d} "+" | ".join(f"{f} {m:.2f} per entry, z {z:+.1f}" for f,(z,p,m) in r["fixed"].items() if f!="none"),flush=True)
