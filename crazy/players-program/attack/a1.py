from base import *
import time
# how sure is the count itself?
for h in("1","23"):
    a={x["loc"]:x["w"] for x in load(Z,h)};b={x["loc"]:x["w"] for x in load(I,h)};k=[q for q in a if q in b]
    d=[len(a[q])-len(b[q]) for q in k]; j={x["loc"]:x["w"] for x in load(Z,h,"join")}; nw=sum(map(len,a.values()))
    print("scribe",h,"lines",len(a),len(b),"words",nw,"ZL/IT same word count %.3f, same parity %.3f"%(np.mean(np.array(d)==0),np.mean(np.array(d)%2==0)),"uncertain (comma) spaces per word %.3f"%((nw-sum(map(len,j.values())))/nw))
s1,s23=flat(load(Z,"1")),flat(load(Z,"23"))
def go(n,L):
    t=time.time();(a,p),(b,q)=twoplayers(L);print(f"{n:46s} restart z {a:+6.2f} p {p:.4f} | carry z {b:+6.2f} p {q:.4f}  {time.time()-t:.0f}s",flush=True)
H=set(np.random.default_rng(3).permutation(sorted(set(s23)))[:len(set(s23))//2]);hA=[x for x in s23 if x in H];hB=[x for x in s23 if x not in H]
for h in("1","23"):
    f=load(Z,h)
    go(f"plant {h} restart",plant(f,s1,s23)); go(f"plant {h} carry",plant(f,s1,s23,restart=False)); go(f"plant {h} carry 80/20",plant(f,s1,s23,own=.6,restart=False)); go(f"plant {h} random halves carry",plant(f,hA,hB,restart=False))
    go(f"plant {h} restart 60/40",plant(f,s1,s23,own=.2)); go(f"plant {h} restart quarter lapse",plant(f,s1,s23,lapse=.25)); go(f"plant {h} carry quarter lapse",plant(f,s1,s23,lapse=.25,restart=False))
for n,f in(("ZL",Z),("IT",I)):
    for h in("23","1","2","3"): go(f"VOYNICH {n} {h}",load(f,h))
for h in("23","1","2","3"): go(f"VOYNICH ZL commas joined {h}",load(Z,h,"join"))
