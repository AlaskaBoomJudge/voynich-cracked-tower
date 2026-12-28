"""Looks made AFTER the Voynich result; none can change the verdict. 1: ZL and IT2a scored exactly like the known texts (100 and 40 shuffles, 2 shuffled-text splits), 8 seeds. 2: how many of all 128 filler-only texts reach the Voynich. 3: where the Voynich lies among planted texts."""
import sys,json; sys.path.insert(0,"mixlatin")
import importlib.util; sp=importlib.util.spec_from_file_location("mx","mixlatin/run.py"); m=importlib.util.module_from_spec(sp); sys.modules["mx"]=m; sp.loader.exec_module(m); np=m.np
def one(a): return a[0],m.score(m.base(a[0]),a[1])
if __name__=="__main__":
    from multiprocessing import Pool
    with Pool(4) as P: X=P.map(one,[(f,s) for f in("ZL","IT") for s in range(11,19)],chunksize=1)
    R=m.load(); ref=m.refs(R); W=[r for r in R if r["n"][0] in("ref","null") and r["n"][1] in("jackdaw","kestrel")]; print(len(W),"filler-only texts from the writers"); V={}
    for f in("ZL","IT"):
        Y=[o for g,o in X if g==f]; J=[m.judge(o,ref) for o in Y]
        for t,vn in m.VN:
            print(f"{f} test {t[1]}: passes in {sum(j[t]['p']<=.05/3 for j in J)} of 8 seeds; p x 3 from {min(3*j[t]['p'] for j in J):.2g} to {max(3*j[t]['p'] for j in J):.2g}")
            for v,n in enumerate(vn): z=np.array([o[t]["z"][v] for o in Y]); V[f,t,v]=np.median(z); w=np.array([r[t]["z"][v] for r in W]); print(f"    {n:36s} z median {np.median(z):5.1f} ({z.min():5.1f} to {z.max():5.1f}); writers at or above the median {int((w>=np.median(z)).sum())}/{len(w)}, highest writer {w.max():.1f}")
    print("\nkept planted texts: lowest, median, highest z of 'common words, run' | spelling, run | test 2 all pairs; ZL %.1f %.1f %.1f, IT2a %.1f %.1f %.1f"%tuple(V[f,*k] for f in("ZL","IT") for k in(("t1",1),("t1",3),("t2",0))))
    for c in m.CASES:
        Y=[r for r in R if r["part"]=="kept" and r["n"][:-1]==["case",*c]]; print(f"{' '.join(map(str,c)):28s}"+" | ".join("%6.1f %6.1f %6.1f"%tuple(np.percentile([r[t]["z"][v] for r in Y],[0,50,100])) for t,v in(("t1",1),("t1",3),("t2",0))))
