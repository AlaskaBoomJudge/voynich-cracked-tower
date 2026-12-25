"""richer first-order models; choose by held-out neighbour likelihood only (never by the two-apart number)"""
import sys,crf_fast; sys.modules['crf']=crf_fast; import crf; from crf_rich import mkr,EXTRA; crf.mk=mkr
from ev import *; from ev import _ids; import multiprocessing as mp, pickle, time, sys
def fold(a):
    nm,k,lam,templ,lang,M=a; S=[s for s in stretches(nm) if not lang or s.lang==lang]; tr=[s for s in S if s.leaf%5!=k]; te=[s for s in S if s.leaf%5==k]
    m=crf.Model(tr,8,templ=templ,minc=5); th=fit(m,m.groups,lam,80); ge=m.prep(te,12); rng=np.random.default_rng(k); o=m.obs(ge); L=nll(np.zeros(m.np),m,ge,o,np.zeros(m.np),False)-nll(th,m,ge,o,np.zeros(m.np),False)
    return [(g.words,[x.page for x,_,_ in g.src],sample(m,g,th,M,rng,1.)) for g in ge],L,[(g.words,[x.page for x,_,_ in g.src],sample(m,g,th,M,rng,1.3)) for g in ge]
if __name__=="__main__":
    P=mp.Pool(5); D={}
    for n,te,lam,lang in [(("rich",TEMPL+EXTRA,50,None),("rich",TEMPL+EXTRA,90,None),("rich, dialect B alone",TEMPL+EXTRA,50,"B"))[int(sys.argv[1])]]:
        t=time.time(); R=P.map(fold,[("ZL",k,lam,te,lang,100) for k in range(5)],1); print(f"=== {n} lam {lam}: held-out gain {sum(r[1] for r in R):.1f} nats  ({time.time()-t:.0f}s)")
        for z,l in ((0,"x1.0"),(2,"x1.3")): parts=[g for r in R for g in r[z]]; report(l,parts); infos(parts,30); _ids.clear()
        pickle.dump([r[0] for r in R],open(f"rich_{lam}_{lang}.pkl","wb"))
