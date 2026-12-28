"""near miss only (chosen AFTER the result): fit check, full sum, page's first line, word j for line j+1. Swap rules of plain.py; the text itself searched 10 times with fresh seeds; planted keys, small and wide sums. near.py N procs"""
import sys; sys.path.append("lettersum"); import plain as Q, numpy as np
X=Q.X; F,K=2,2
def job(a):
    ver,v,b,seed=a; s,Z,rows=Q.setup(ver,v); rng=np.random.default_rng(seed); R=rows(F); k=R["r"][X.permg(R["g"],rng)] if b else R["r"]
    return ver,v,b,float(X.one(s,F,K,"fit",R,k,X.tables(s,F,K,"fit",R),rng)[0]),(np.bincount(R["g"])==1).sum(),len(R["i"])
if __name__=="__main__":
    n=int(sys.argv[1]); from multiprocessing import Pool
    with Pool(int(sys.argv[2])) as P:
        A=[(t,v,b,7*10**6+b+1000*(b==0)*r) for t in("ZL","IT") for v in Q.V for b in range(n+1) for r in range(10 if b==0 else 1)]
        r=P.map(job,A,chunksize=8); pl=P.map(Q.pjob,[(v,F,K,w,900+i) for v in Q.V for w in(0,1) for i in range(10)],chunksize=4)
    print(f"\n===== NEAR MISS (chosen after the result): fit, full sum, page line 1, {n} shuffles. z of the text: middle [lowest, highest] of 10 searches | p of the middle one | planted found at z over 3.32: small sums, wide sums")
    for v in Q.V:
        for t in("ZL","IT"):
            N=np.array([x[3] for x in r if x[:2]==(t,v) and x[2]]); a=np.array([x[3] for x in r if x[:2]==(t,v) and not x[2]]); m,sd=N.mean(),N.std(); i=[x for x in r if x[:2]==(t,v)][0]; g=lambda w:sum((y-m)/sd>3.32 for q,y in pl if y is not None and q[0]==v and q[3]==w)
            print(f"{v:7s} {t}: z {(np.median(a)-m)/sd:+.2f} [{(a.min()-m)/sd:+.2f}, {(a.max()-m)/sd:+.2f}] | p {((N>=np.median(a)).sum()+1)/(n+1):.3f}"+(f" | {g(0)}/10 {g(1)}/10" if t=="ZL" else "")+f" | {i[5]} lines, {i[4]} key words with no swap partner")
