"""Concept 6: power for one scribe, for spells of whole pages when sheet order is partly lost; reference excess of plain fakes."""
import sys; sys.argv=["x","tmp_attack"]
import os,time
src=os.path.join(os.path.dirname(os.path.abspath(__file__)),"..","concept6_migraine"); sys.path.insert(0,src)
from c6 import *
code=open(os.path.join(src,"practice6.py"),encoding="utf8").read().replace('fo=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),f"practice_{sys.argv[1]}.txt"),"w",encoding="utf8")','fo=open(os.devnull,"w")').split('if __name__')[0]
exec(code)
t0=time.time(); f=lambda p:f"p<=.02 {np.mean(np.array(p)<=.02):.2f} p<=.002 {np.mean(np.array(p)<=.002):.2f}"
def ex(Q): return sum(q["raw"][:,0].sum() for q in Q)/sum(q["raw"][:,1].sum() for q in Q)
for pk in (.1,.2,.3):
    r={h:[] for h in ("123","1","2","3")}; g={h:[] for h in r}; e=[]
    for s in range(10):
        P=attack(shuf(np.random.default_rng(500+s)),np.random.default_rng(700+s),pk,"lines")
        for h in r: Q=prep([dict(p) for p in P if p["hand"] in h]); a=lines_test(Q,1000); r[h].append(a[0]); 
        e.append(ex(prep([dict(p) for p in P])))
    print(f"attacks in a page, peak {pk:.0%}, excess {np.mean(e):.2f}",{h:f(v) for h,v in r.items()},round(time.time()-t0),flush=True)
def scramble(P,frac,rng):
    """attack placed in an ORIGINAL order where a share of sheets sat elsewhere in the same scribe-section family"""
    return P
for pk in (.2,.3):
    for frac in (0,.3,.6):
        r=[]
        for s in range(10):
            rng=np.random.default_rng(900+s); P=shuf(rng); S={}
            for i,p in enumerate(P): S.setdefault((p["sheet"],p["hand"]+p["sec"]),[]).append(i)
            fam={}
            for k,x in S.items(): fam.setdefault((k[1],len(x)),[]).append(x)
            idx=[p["idx"] for p in P]; orig=list(idx)
            for F in fam.values():
                m=[i for i in range(len(F)) if rng.random()<frac]
                for a,b in zip(m,rng.permutation(m) if m else []):
                    for x,y in zip(F[a],F[b]): orig[x]=idx[y]
            for p,o in zip(P,orig): p["idx"]=o
            last=P[-1]["idx"]; P[-1]["idx"]=max(orig); P=attack(P,rng,pk,"pages") 
            for p,i in zip(P,idx): p["idx"]=i
            r.append(pages_test(prep(P),1000)[0])
        print(f"attacks over ~6 pages, peak {pk:.0%}, {frac:.0%} of sheets since moved:",f(r),round(time.time()-t0),flush=True)
print("excess: shuffled lines",round(ex(prep(shuf(np.random.default_rng(1)))),2),"join-only",round(ex(prep(seam(1))),2),*[f"{n} {ex(prep(fill(rd(n)))):.2f}" for n in ("naibbe","selfcopy_1","selfcopy_2","latin_clean","italian_clean","german_clean")])
