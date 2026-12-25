from pagekey import *
if __name__=="__main__":
    for e in("ZL","IT"):
        for h in("23","1"):
            for s in(4,5): print("VOYNICH",e,h," | ".join(f"stretch {B}: {t} repeats, luck {m:.1f}, z {z:.1f}" for B in(250,1000) for t,m,z in[pagerep(VO[e,h],B,seed=s)]),flush=True)
