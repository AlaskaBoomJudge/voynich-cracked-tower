"""Learning sheets only. How much does the missing slot file matter? And how much of the real text does the stand-in accept?"""
import sys,json,warnings,numpy as np; warnings.filterwarnings("ignore")
from collections import Counter
from load import skribe
S,M=skribe(sys.argv[1]); R=S.L_REAL; W=[w for l in R for w in l["ws"]]
bad=Counter(w for w in W if not M.slot_ok(w)); print(sys.argv[1],"real words the stand-in accepts %.1f%%"%(100-100*sum(bad.values())/len(W)),bad.most_common(8))
M.set_reference(R); real=M.evaluate(R)
n=[0,0]; f=M.slot_ok
def count(w): r=f(w); n[0]+=1; n[1]+=r; return r
M.slot_ok=count; S.Escriba().write(seed=1); M.slot_ok=f; print("  drafts accepted while writing %.1f%%"%(100*n[1]/n[0]))
for name,kw in (("with rebuilt slots",{}),("slots switched off",dict(use_slots=False))):
    E=[M.evaluate(S.Escriba(**kw).write(seed=s)) for s in range(1,6)]; g={k:float(np.mean([e[k] for e in E])) for k in real}
    ok=M.compare(real,g); err=[abs(g[k]/real[k]-1) for k in real if real[k] and real[k]==real[k] and g[k]==g[k]]
    print("  %-22s his own measures within 25%%: %d of %d, median error %.3f"%(name,sum(ok.values()),sum(v==v for v in real.values()),np.median(err)),"| word length %.2f (%.2f) spread %.2f (%.2f) types %d (%d)"%tuple(x for k in ("[R2.6] Mean word length (glyphs)","[R2.6] SD of word length","Word types") for x in (g[k],real[k])))
