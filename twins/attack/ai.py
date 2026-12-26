"""The missing opponent: different letters by construction, seen by the tiny AI (fold 0, seed 1), beside the planted twins and the Voynich copies of the same fold."""
import re
s=open("twins/ai/analyze.py",encoding="utf8").read(); s=s[:s.index("VP=[")]; exec(s)
P={"zl":("ai","m_zl_small_0_1",["CS","tk","pf","TK","lr"]),"twA":("ai","m_twA_small_0_1",["tT","uU","ei"]),"twB":("ai","m_twB_small_0_1",["rR","aA"]),"opA":("attack","m_opA",["tk","pf","CS","lr","dn","td"]),"opB":("attack","m_opB",["ei","ao","uo","bp","mn","rs"]),"opC":("attack","m_opC",["CS","kt","lr","pf","TK","dk"])}
N=dict(zl="Voynich",twA="planted twins A (t free, u leaning; e/i real letters)",twB="planted twins B (r free, a leaning)",opA="slot text, all letters different",opB="Latin letter chain, all letters different",opC="Naibbe cipher")
import os
src=s
for T,(d,f,pp) in P.items():
    if not os.path.exists(f"twins/{d}/gpu/{f}.npz"): continue
    TX=T; exec(src.replace("twins/ai",f"twins/{d}")); L,o,_=one(f"twins/{d}/gpu/{f}.npz"); print(N[T])
    for q in pp:
        if q[0] in L and q[1] in L:
            i,j=L.index(q[0]),L.index(q[1]); print(f"   {q}  AI likeness {o['cos'][i,j]:.2f} swap {o['swap'][i,j]:.2f} hit {100*o['hitB'][i,j]:.0f}% | counts likeness {o['c_cos'][i,j]:.2f} swap {o['c_swap'][i,j]:.2f} hit {100*o['c_hitB'][i,j]:.0f}%")
