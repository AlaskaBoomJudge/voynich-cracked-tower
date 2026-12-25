import sys
from own import *
from repractice import *
def one(a):
    k,m,s=a; r=np.random.default_rng([31,s,len(k)]); t=make(k,r); return k,m,runpages(pg,t,300,m)[0]
if __name__=="__main__":
    J=[(k,m,s) for m in("quire","any") for k in("fitted levels","wandering","cycle 7 50 book regular","cycle 12 50 book regular","cycle 12 25 book regular","cycle 28 50 book regular") for s in range(30)]; res=defaultdict(list)
    with Pool(2) as P:
        for k,m,p in P.imap(one,J): res[m,k].append(p)
    for k,v in res.items(): print(k,"p<=.05 %.2f"%np.mean(np.array(v)<=.05),flush=True)
