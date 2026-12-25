import sys;sys.path.insert(0,sys.argv[1])
from fakes import *
from practice import TEN
num=lambda w:bool(re.fullmatch(r"\d+|[ivxlcj]{2,}|[ivxj]",w)) and w not in("i","mi","di","vi","ci","li","il")
unit=lambda w:bool(re.fullmatch(r"lot|loth?|lott|pfunt|pfund|libr[ae]?|libre|lib|onci?[ae]|onze|onz[ae]|oncie|once|onde|dram\w+|quart\w*|scrup\w+|mezz[oa]|uncia\w*|selibra\w*|sextari\w*|cyath\w*|scripul\w*|drachm\w*|manipul\w*",w))
for f in(ZL,IT):
    E=voynich(f);O=strip(E);print(f,len(E),len(O),sum(len(o[2])for o in O),Counter(o[1]for o in O))
for k in TEN+["trotula","egerton_herbs","guerrini"]:
    E=BOOKS[k]();X=[e for e in E if 14<=len(e)<=115];C=Counter(w for e in X for w in e)
    print("\n##",k,len(E),len(X)); print(" num",[(w,c) for w,c in C.most_common() if num(w)][:18]); print(" unit",[(w,c) for w,c in C.most_common() if unit(w)][:14])
    for e in X[20:22]: print("   ",' '.join(e)[:260])
