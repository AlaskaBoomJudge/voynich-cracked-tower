"""ADAPTED from copying/fitsmall.py: same search, but learns from the EVEN sheets (the other half), so that both halves can be judged.
Smaller refit: his loss, his search, 24 sets / 6 kept / 4 texts / 40 generations. One process per search. fitsmall.py group seed"""
import sys,pathlib; sys.dont_write_bytecode=True; sys.path.insert(0,str(pathlib.Path(__file__).resolve().parent.parent/'copying'))
from score import *; from groups import prep,hand,units
import time
POP,KEEP,NT,GEN=24,6,4,40
g,seed=sys.argv[1],int(sys.argv[2]); s=sheets(g); tr=s[1::2]; ex=T.words_of(tr[:1]); lay=tr[1:]; lsw,mx=hand(tr); P=mfit.Parameters
default={**P.DEFAULT,**P.HAND_DEFAULT}; ranges={**P.RANGES,**P.HAND_RANGES}
if g!="home": vs.Scribe.LINE_START_WEIGHTS=lsw; default["maxlen"]=mx
M=vs.Metrics; tgt,err=M.jackknife(units(g,lay),random.Random(103)); scale={k:max(err[k],.03*abs(tgt[k]),.01) for k in tgt if not math.isnan(tgt[k])}; stab=M.calculate_spreads_between_bifolia(units(g,lay))
def loss(par,seeds):
    rng=random.Random(seeds[0]*7+1); A=[];B=[]
    for q in seeds:
        t=units(g,vs.Scribe(ex,par,random.Random(q)).write(lay)); A.append(M.whole_text_metrics(t,rng,shuffles=4)); B.append(M.calculate_spreads_between_bifolia(t))
    z=0
    for k in scale:
        v=[a[k] for a in A if not math.isnan(a[k])]
        if v: z+=((sum(v)/len(v)-tgt[k])/scale[k])**2
    try: return z+M.stability_penalty(mfit.EvolutionarySearch.average_stability(B),stab)
    except (ValueError,ZeroDivisionError): return z+100
rng=random.Random(seed); pop=[]
for _ in range(POP): p=dict(default); [p.__setitem__(n,rng.uniform(*ranges[n])) for n in ranges]; pop.append(p)
t0=time.time(); ck=ROOT/'battle/fits'/f"swap_{g}_{seed}.ck.json"
for gen in range(GEN):
    sd=[1000*gen+seed*100000+r for r in range(NT)]; sc=sorted(((loss(p,sd),i) for i,p in enumerate(pop))); best=[pop[i] for _,i in sc[:KEEP]]
    if gen%5==0 or gen==GEN-1: print(g,seed,gen,round(sc[0][0],1),round(time.time()-t0),"s",flush=True); json.dump(best,open(ck,"w"))
    step=.15*(1-gen/GEN)+.02; pop=list(best)
    while len(pop)<POP:
        a,b=rng.sample(best,2); c=dict(default)
        for n,(lo,hi) in ranges.items(): c[n]=min(hi,max(lo,(a if rng.random()<.5 else b)[n]+rng.gauss(0,step*(hi-lo))))
        pop.append(c)
fin=sorted(((loss(p,[7000000+r for r in range(20)]),i) for i,p in enumerate(best))); par=best[fin[0][1]]
json.dump(dict(loss=fin[0][0],his=loss(HIS,[7000000+r for r in range(20)]),params=par,seconds=time.time()-t0),open(ROOT/'battle/fits'/f"swap_{g}_{seed}.json","w"),indent=1); ck.unlink(); print(g,seed,"final",round(fin[0][0],1))
