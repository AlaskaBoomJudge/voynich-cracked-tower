"""Attack: (i) would TRUE numbers beat a letter chain trained on them? (ii) a notation that changes by page block: do neighbouring pages fit 4 slots of 9 better than the same number of words drawn from the whole scribe?"""
import sys; sys.path[:0]=["kabbalah/numbers","pixels","numerals"]
from a_shape import *
def fit1(a):
    n,ws,D,s=a; r=run(("",ws,4,D,s,.5,"B")); return n,r[5],r[6]
def cutb(ws,m): return [ws[i:i+m] for i in range(0,len(ws)-m+1,m)]
if __name__=="__main__":
    V=voy(); w={h:[x for _,L in V[h] for l in L for x in l] for h in V}; J=[]
    N={"Hebrew 1-9999":[heb(i) for i in nat(10000,1)],"Greek 1-9999":[grk(i) for i in nat(10000,1)],"Roman 1-9999":[roman(i) for i in nat(10000,1)],"Hebrew uniform":[heb(int(i)) for i in np.random.default_rng(4).integers(1,10000,10000)]}
    for k in(1,2,3): N[f"Voynich digits, {k} spellings"]=homo(w["3"],k,10000,3)
    N["Voynich digits, 1 spelling, 15% damaged"]=homo(w["3"],1,10000,3,.15)
    for n,x in N.items():
        ch=chain(x,len(x),5)
        for D in(9,27):
            for s in(1,2): J+=[(f"{n} | {D} forms | numbers",x,D,s),(f"{n} | {D} forms | own chain",ch,D,s)]
    m=1500
    for h in "123":
        c=chain(w[h],len(w[h]),7); allw=list(w[h]); random.Random(5).shuffle(allw)
        for t,x in(("pages in order",w[h]),("words mixed",allw),("chain of all",c)):
            for i,b in enumerate(cutb(x,m)): J+=[(f"blocks, scribe {h}, {t}",b,9,s) for s in(1,2)]
    # known answer: numbers whose signs for digits change with every block of 1500
    dr=[]
    for i in range(6): dr+=homo(w["123"[i%3]],1,m,40+i)
    mx=list(dr); random.Random(6).shuffle(mx)
    for t,x in(("pages in order",dr),("words mixed",mx)):
        for b in cutb(x,m): J+=[(f"blocks, numbers with a new notation each block, {t}",b,9,s) for s in(1,2)]
    R=defaultdict(list)
    with Pool(2) as p:
        for n,a,b in p.imap(fit1,J,chunksize=1): R[n].append((a,b))
    for n in R: x=np.array(R[n]); print(f"{n:<75} running {x[:,0].mean():.1f} (se {x[:,0].std()/len(x)**.5:.1f}) distinct {x[:,1].mean():.1f} (se {x[:,1].std()/len(x)**.5:.1f}) n={len(x)}",flush=True)
