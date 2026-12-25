"""bundle number by distance for many fakes"""
from mk import *
from multiprocessing import Pool
VL=lambda e,h="23":rd(f"texts4/Voynich_{e}_{h}~0~0.txt")
KS=[("process",0,0),("memory",0,0),("process",1,0),("memory",1,0),("line word",0,0),("line apart",0,0),("jump",0,0),("linked",0,0),("linked",1,0),("process",0,1),("process",1,1),("none",1,0)]
def job(a):
    e,(kind,rep,pv),seed=a; S=Src(VL(e))
    if kind=="none": b=np.zeros(6); p=None; b,p=tune(S,kind,seed,True)
    else: b,p=tune(S,kind,seed,rep,pv)
    O=make(S,kind,b,seed+500,p); n=f"{e} {kind}{' +near repeats' if rep else ''}{' per variable' if pv else ''} {seed}"; X=words(S,O); pickle.dump(X,open(HERE+"f_"+n.replace(" ","_")+".pkl","wb")); return n,np.round(b,2),round(float(p),3),row(X)
def row(X):
    T=Tx(X); return excess(T,inline(T,(1,2,3,4,5,6)),"250",30)
def line(n,o,extra=""):
    b=lambda v,m,k:o[k,v][0]/o[k,m][0] if abs(o[k,m][0])>.15 else float("nan")
    f=lambda v,m:np.mean([o[k,v][0] for k in(1,2,3)])/np.mean([o[k,m][0] for k in(1,2,3)])
    g=lambda v,m:np.mean([o[k,v][0] for k in(2,3)])/np.mean([o[k,m][0] for k in(2,3)])
    return f"{n:38s} like {np.mean([o[k,'m'][0] for k in(1,2,3)]):4.2f} near {np.mean([o[k,'near'][0] for k in(1,2,3)]):4.2f} far23 {(o[2,'far'][0]+o[3,'far'][0])/2:5.2f} | BUNDLE 1-3 {f('v','m'):5.2f}  lag1 {b('v','m',1):6.2f} lag2 {b('v','m',2):5.2f} lag3 {b('v','m',3):6.2f}  lags2-3 {g('v','m'):5.2f} | >2 changes: 1-3 {f('v_far2','m_far2'):5.2f} lags2-3 {g('v_far2','m_far2'):5.2f} | like by lag "+" ".join(f"{o[k,'m'][0]:4.1f}" for k in range(1,7))+" "+extra
if __name__=="__main__":
    J=[("ZL",k,s) for k in KS for s in(1,2,3)]+[("IT",k,s) for k in KS[:4]+KS[4:6]+[KS[8]] for s in(1,2)]
    with Pool(5) as p:
        for e in("ZL","IT"): print(line("VOYNICH "+e,row(VL(e))),flush=True)
        for h in("ZL","IT"): print(line("VOYNICH scribe1 "+h,row(VL(h,"1"))),flush=True)
        for n,b,pr,o in p.imap(job,J): print(line(n,o,f"beta {b} rep {pr}"),flush=True)
