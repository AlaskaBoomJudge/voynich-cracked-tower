"""Which passes need copying? The study's own 40 tests, their code, on cut-down programs. Also a letter chain that sees only the model sheet, and o/qo counts."""
from own import *; sys.path.insert(0,str(ROOT/"copying"))
from score import *
import score

from base import sheets as SH
h=SH("home"); tr,te=h[0::2],h[1::2]; ex=T.words_of(tr[:1]); ref=reference(tr)
if __name__=="__main__":
    r,e=jk(te,ref); C={}; N=40
    def go(n,f): 
        C[n]=table(r,e,[both(f(9000+i),ref,i) for i in range(N)]); print(n,"\n   ",summary(C[n]),flush=True)
    P=lambda **k:(lambda s:vs.Scribe(ex,{**HIS,**k},random.Random(s)).write(te))
    go("program",P()); go("no own copying",P(p_sample=1)); go("own copying only",P(p_sample=0)); go("no sheet shift",P(bifolio_habit_shift=0)); go("no line rule",P(p_first=0,p_last=0,p_par=0))
    go("model words, no edits",P(p_sample=1,p_unchanged=1)); c1=Chain(tr[:1]); go("chain, model sheet",lambda s:c1.write(te,random.Random(s))); c2=Chain(te); go("chain, other pages?",lambda s:Chain(tr[1:3]).write(te,random.Random(s)))
    ks=list(r); print(f"{'':20s}{'book':>8s}"+"".join(f"{c[:14]:>16s}" for c in C))
    for k in ks: print(f"{k[:20]:20s}{r[k]:8.2f}"+"".join(f"{c[k][2]:9.2f}{c[k][4]:+7.1f}" if k in c else " "*16 for c in C.values()))
