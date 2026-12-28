"""d.py: few filler lines (10%, 20%), added after seeing that 30% filler hurts the fit check much; my planting against the ORIGINAL planting with the same share of wrong key words."""
import sys; sys.path.insert(0,"lettersum/attack"); from a import *
def orig(a):
    kind,wide,noise,seed=a; s,Z=X.glob("ZL"); rng=np.random.default_rng([5,kind,wide,seed]); r=X.plant(s,Z,0,kind,wide,0.,rng,noise); 
    if r is None: return a,None
    R=s.rows(0,"fit"); return a,float(X.one(s,0,kind,"fit",R,r[1][R["r"]],X.tables(s,0,kind,"fit",R),rng)[0])
if __name__=="__main__":
    from multiprocessing import Pool
    mu,sd=[.05,.06,.03],[.89,.95,.84]
    with Pool(3) as P:
        q=P.map(job,[(k,m,f,r) for k in range(3) for m in("small","loose","even") for f in(.1,.2) for r in range(12)],chunksize=2); o=P.map(orig,[(k,w,f,r) for k in range(3) for w in(0,1) for f in(.2,.3,.6) for r in range(12)],chunksize=2)
    for k in range(3):
        for m in("small","loose","even"):
            for f in(.1,.2): x=[y for y in q if y["a"][:3]==(k,m,f) and not y.get("bad")]; print("mine",k,m,f,len(x),"fit found",sum((y["z"]-mu[k])/sd[k]>3.32 for y in x),"link found",sum(y["link"][2]<=.05 for y in x),"r %.3f"%np.mean([y["link"][0] for y in x]),"true r %.3f"%np.mean([y["true"] for y in x]))
        for w in(0,1):
            for f in(.2,.3,.6): x=[z for a,z in o if a[:3]==(k,w,f) and z is not None]; print("original planting",k,("small","wide")[w],f,len(x),"fit found",sum((z-mu[k])/sd[k]>3.32 for z in x))
