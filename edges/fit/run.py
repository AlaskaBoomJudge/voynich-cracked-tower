"""The Voynich, once, after practice."""
from voy import *; from realrun import multi,show; from collections import Counter
def go(code,s,sec,**kw):
    o,inf=build(code,s,sec); cnt=Counter(w for x in o for d in x["lines"] for w in d["words"][1:]); nat=inf["nat"]; ad=tot=0
    for x in o:
        for d in x["lines"]:
            w=d["words"][0]; rest=w[1:]; off=w[0] in "ydsoq" and len(glyphs(rest))>=2 and cnt[rest]>=3; tot+=1; ad+=off
            d["Woff"]=x["scale"]*nat(rest) if off else d["W"]; d["Wnochange"]=np.nan if off else d["W"]
    show("%s scribe %s %s"%(code,s,sec or "all"),multi(o,inf["med"],("Wbox","Woff","Wnochange"),**kw)); return ad/tot
for code in("ZL","IT"):
    for s,sec in(("3","S"),("3",None),("2",None),("23",None),("1",None)): print("   first words with a removable sign: %.0f%%"%(100*go(code,s,sec)))
