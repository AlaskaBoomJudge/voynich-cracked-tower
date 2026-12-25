"""File check: layout kept, kit reads every word back, learning-sheet comparison only"""
import sys; from pathlib import Path; sys.dont_write_bytecode=True
from kit import *
from ring import copied
R=B/"round2/texts"
for f in sorted(R.glob("e3_*.txt")):
    r=f.name.split(".")[1]; s=f.read_text(encoding="utf8"); t=parse(s); lay=parse((B/f"give/{r}.layout.txt").read_text(encoding="utf8"))[0]; learn=parse((B/f"give/{r}.learn.txt").read_text(encoding="utf8"))[0]
    shape=lambda x:[(b["key"],[(p["name"],[(q,len(l)) for q,l in p["lines"]]) for p in b["pages"]]) for b in x]
    c=[copied(x,learn) for x in t[:4]]; W=sum((T.words_of(x) for x in t),[]); V=T.words_of(learn)
    print(f.name,"texts",len(t),"distinct",len({str(x) for x in t}),"layout kept",all(shape(x)==shape(lay) for x in t),"round trip",dump(t)=="\n".join(x for x in s.splitlines() if x[0]!="#")+"\n","| signs/word %.2f learn %.2f"%(np.mean([len(w) for w in W]),np.mean([len(w) for w in V])),"| known %.0f%%, copied runs %.2f%%, longest %.1f, with slack %.1f%%"%tuple(np.mean(c,axis=0)[:4]),"| braces per 1000: %.1f learn %.1f"%(1000*np.mean([any(u[0] in "{@" for u in w) for w in W]),1000*np.mean([any(u[0] in "{@" for u in w) for w in V])))
