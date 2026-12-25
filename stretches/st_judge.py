"""Applies the frozen marks of PROTOCOL.md to st_*.jsonl. Main score: whole agreement (wagree), highest over the guides."""
from st_sum import load
import numpy as np,collections
NOG=("messy_vienna4135","french_412","dutch_herne"); KS=("wagree","halves","agree","unseen","wfit")
top=lambda R,k="wagree":max(R,key=lambda d:d[k])
def line(n,R):
    b=top(R); sm=[d for d in R if d["same"]]; t=f"  {n[:66]:66s} own {R[0]['own']:5.0f}  best {b['wagree']:.2f} {b['guide']}{'*' if b['same'] else ''}"
    if "right" in b: t+=f"  right {b['right']}/{b['of']}, sure {b['sureright']}/{b['nsure']}"
    if sm: q=max(sm,key=lambda d:d["right"]/d["of"]); t+=f"  | best possible same-tongue {q['right']}/{q['of']} {q['guide']}"
    return t
if __name__=="__main__":
    X,C,DC=load("exam"),load("ctl"),load("devctl"); E=load("hard"); V=load("voy"); M=load("mix"); cut={}
    for n in("star","bath"):
        print(f"\n######## {n}"); c={k:R for k,R in C.items() if k.startswith(n+"|")}
        for kind in("shuffled","join+place","copy-change"):
            r=[R for k,R in c.items() if kind in k]
            if r: print(f"  control {kind:12s} n {len(r):2d} "+"  ".join(f"{q} max {max(top(R,q)[q] for R in r):.2f} mean {np.mean([top(R,q)[q] for R in r]):.2f}" for q in KS))
        cu={q:max([top(R,q)[q] for R in c.values()] or [np.nan]) for q in KS}; cut[n]=cu; cw=cu["wagree"]; print("  THE CUT",{k:round(v,2) for k,v in cu.items()},"texts",len(c),"guides",{len(R) for R in c.values()})
        ex={k:R for k,R in X.items() if k.startswith(n+"|")}
        for k,R in ex.items(): print(line(k,R))
        real={k:R for k,R in ex.items() if not k.endswith(NOG)}; up=[R for R in real.values() if top(R)["wagree"]>cw]; same=[R for R in up if top(R)["same"]]
        sr=sum(top(R)["sureright"] for R in same); ns=sum(top(R)["nsure"] for R in same)
        print(f"  MARK 1 above cut {len(up)} of {len(real)} (need half) | MARK 2 right-language guide {len(same)} of {len(up)} (need 80%) | MARK 3 agreed words right {sr} of {ns} (need 60%)")
        hi=[R for R in ex.values() if top(R)["wagree"]>=.65]; ok=[R for R in hi if top(R)["same"] and top(R)["right"]>=.4*top(R)["of"]]; print(f"  READING LEVEL .65: {len(hi)} texts reach it, {len(ok)} of them right language and 40%+ right (need 80%)")
        for q in KS[1:]: print(f"    beside it, {q}: above cut {sum(top(R,q)[q]>cu[q] for R in real.values())} of {len(real)}, best guide in right language {sum(top(R,q)['same'] for R in real.values() if top(R,q)[q]>cu[q])}")
        rr=[(d['wagree'],d['right']/d['of']) for R in ex.values() for d in R if 'right' in d]; print(f"    over {len(rr)} same-tongue tries: correlation of score with share right {np.corrcoef(np.array(rr).T)[0,1]:.2f}")
        for h in("2 spellings","3 spellings","abbreviated"):
            r={k:R for k,R in E.items() if k.startswith(n+"|") and k.endswith(h)}
            if r: b=[top(R) for R in r.values()]; print(f"  HARD {h}: above cut {sum(d['wagree']>cw for d in b)} of {len(b)}, reading level {sum(d['wagree']>=.65 for d in b)}; score {[round(d['wagree'],2) for d in b]}; share right {[round(d['right']/d['of'],2) for d in b]}")
        for k,R in V.items():
            if k.startswith(n+"|"): print(line(k,R),"|",{q:(round(float(top(R,q)[q]),2),top(R,q)["guide"]) for q in KS},"above cut",{q:bool(top(R,q)[q]>cu[q]) for q in KS})
        for e in("ZL","IT"):
            v=V.get(f"{n}|{e}|VOYNICH"); m=[R for k,R in M.items() if k.startswith(f"{n}|{e}|")]
            if v and m:
                for q in KS+("own",): a=top(v,q)[q]; z=sorted(top(R,q)[q] for R in m); print(f"  MIX {e} {q}: stretch {a:.2f}, mixes {[round(float(x),2) for x in z]}, above {sum(a>x for x in z)} of {len(z)}")
    L=load("ladder")
    if L:
        print("\n######## size ladder (one full-size guide in the same language)")
        for h in("clean","2 spellings","abbreviated"):
            for s in(4000,7000,10000,15000,20000,40000,80000):
                r=[R[0] for k,R in L.items() if k.startswith(f"{s}|") and k.endswith(h)]
                if r: print(f"  {h:12s} {s:6d} words: share right {[round(d['right']/d['of'],2) for d in r]} mean {np.mean([d['right']/d['of'] for d in r]):.2f}  score {[round(d['wagree'],2) for d in r]}  own {[round(d['own']) for d in r]}")
    F=load("even")
    if F:
        print("\n######## one book against five books mixed")
        for k,R in F.items(): print(line(k,R),f"halves {top(R,'halves')['halves']:.0f}")
