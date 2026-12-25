"""richer first-order model: adds near-whole-word classes and dialect-specific tables"""
import crf; from crf import *
def mkr(S):
    C=mk(S); c=Counter(w for s in S for w in s.w); top={w for w,_ in c.most_common(250)}
    C["w9"]=lambda w:w if w in top else units(w)[:2]+"."+units(w)[-2:]
    C["f3"]=lambda w:units(w)[:3]; C["l3"]=lambda w:units(w)[-3:]
    return C
crf_mk=crf.mk
class RModel(Model):
    pass
EXTRA=[("w9","w9"),("w9","f2"),("l2","w9"),("w9","fl"),("fl","w9"),("f3","f3"),("l3","f3"),("w9","tl"),("tl","w9"),("f2l2","f2l2")]
