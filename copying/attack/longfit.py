"""Longer search for one group: his 32 sets, 8 kept, 8 texts per set (his 20), 60 generations; half of the first sets come from the study's two searches. Fitting half only. longfit.py group seed gens"""
from own import *; sys.path.insert(0,str(ROOT/"copying")); import time
sys.argv,av=[sys.argv[0]],sys.argv
from groups import prep,hand,units
from score import mfit
g,seed,GEN=av[1],int(av[2]),int(av[3]); POP,KEEP,NT=32,8,8; s,tr,te,ex=prep(g); lay=tr[1:]; lsw,mx=hand(tr); P=mfit.Parameters
default={**P.DEFAULT,**P.HAND_DEFAULT}; ranges={**P.RANGES,**P.HAND_RANGES}
import base; base.vs.Scribe.LINE_START_WEIGHTS=lsw; default["maxlen"]=mx; M=base.vs.Metrics
tgt,err=M.jackknife(units(g,lay),random.Random(103)); scale={k:max(err[k],.03*abs(tgt[k]),.01) for k in tgt if not math.isnan(tgt[k])}; stab=M.calculate_spreads_between_bifolia(units(g,lay))
def loss(par,seeds,detail=False):
    rng=random.Random(seeds[0]*7+1); A=[];B=[]
    for q in seeds: t=units(g,base.vs.Scribe(ex,par,random.Random(q)).write(lay)); A.append(M.whole_text_metrics(t,rng,shuffles=4)); B.append(M.calculate_spreads_between_bifolia(t))
    z={}
    for k in scale:
        v=[a[k] for a in A if not math.isnan(a[k])]
        if v: z[k]=((sum(v)/len(v)-tgt[k])/scale[k])**2
    z["stability penalty"]=M.stability_penalty(mfit.EvolutionarySearch.average_stability(B),stab)
    return z if detail else sum(z.values())
if __name__=="__main__":
    out=ROOT/f"copying/attack/long_{g}_{seed}.json"; rng=random.Random(seed); old=[json.load(open(ROOT/f"copying/fit_{g}_{q}.json"))["params"] for q in (11,12)]; pop=list(old); t0=time.time()
    while len(pop)<POP:
        p=dict(default)
        for n,(lo,hi) in ranges.items(): p[n]=rng.uniform(lo,hi) if len(pop)%2 else min(hi,max(lo,rng.choice(old)[n]+rng.gauss(0,.15*(hi-lo))))
        pop.append(p)
    log=[]
    for gen in range(GEN):
        sd=[1000*gen+seed*100000+r for r in range(NT)]; sc=sorted((loss(p,sd),i) for i,p in enumerate(pop)); best=[pop[i] for _,i in sc[:KEEP]]; log.append(round(sc[0][0],1))
        json.dump(dict(gen=gen,log=log,best=best,seconds=time.time()-t0),open(out,"w"))
        step=.15*(1-gen/GEN)+.02; pop=list(best)
        while len(pop)<POP:
            a,b=rng.sample(best,2); c=dict(default)
            for n,(lo,hi) in ranges.items(): c[n]=min(hi,max(lo,(a if rng.random()<.5 else b)[n]+rng.gauss(0,step*(hi-lo))))
            pop.append(c)
    q=[7000000+r for r in range(20)]; fin=sorted((loss(p,q),i) for i,p in enumerate(best)); par=best[fin[0][1]]
    json.dump(dict(done=1,loss=fin[0][0],log=log,params=par,detail=loss(par,q,True),old=[loss(p,q) for p in old],seconds=time.time()-t0),open(out,"w"),indent=1)
