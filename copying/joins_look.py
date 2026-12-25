"""Why does the program join the wrong signs? Fitting half only."""
from repair import *
if __name__=="__main__":
    lay=tr[1:]; ref=reference(tr)
    big=sorted(ref.items(),key=lambda x:-abs(x[1][0])*x[1][1]**.5)[:14]
    def writer(par,i,pre=False):
        v=V(ex,{**HIS,**par},random.Random(i))
        if pre: # memory filled from all 12 fitting sheets, line by line, instead of the model page alone
            v.habits.pair_weight.clear(); v.habits.preceding_weight.clear()
            for l in T.lines_of(tr):
                pv=None
                for w in l: v.habits.remember(w,pv); pv=w
        return v.write(lay)
    exl=[dict(key=0,pages=tr[0]["pages"])]; rows={"model page":[reference(exl)]}
    for n,p,pre in (("program",{},0),("no sheet shift",dict(bifolio_habit_shift=0),0),("memory of 12 sheets",{},1),("12 sheets, no shift",dict(bifolio_habit_shift=0),1),("12 sheets, spaces apart, joins kept",dict(space=1,keep_joins=1),1),("the same, picks by join",dict(space=1,keep_joins=1,pickjoin=10),1)):
        X=[writer(p,i,pre) for i in range(12)]; rows[n]=[reference(x) for x in X]; m=[both(x,ref,1) for x in X]
        print(f"{n:38s} join likeness {np.mean([a['join_kind'] for a in m]):.2f}  join amount {np.mean([a['junction, bits'] for a in m]):.3f} bits, sheet likeness {np.mean([a['bifolio island'] for a in m]):.3f}")
    print("\nlog(observed/expected) of the strongest real joins"); print(f"{'join':8s}{'book':>7s}"+"".join(f"{n[:18]:>20s}" for n in rows))
    for k,(v,x) in big: print(f"{k[0]}>{k[1]:6s}{v:7.2f}"+"".join(f"{np.mean([t.get(k,(0,0))[0] for t in R]):20.2f}" for R in rows.values()))
