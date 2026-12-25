from lib import *
from practice import UN,RH,PR
import time; t0=time.time()
print("1 exact search vs their search, exact null p (theirs = margins drift; fair = margins kept); 1000 draws",flush=True)
VT={}
TX={**UN,"Archpoet":RH["Archpoet songs (rhymed)"],"Yunus":RH["Yunus Emre (rhymed)"],"Platearius":PR["Platearius prose"]}
for t,f in VO:
    for h in "123": VT[t+h]=tab(pairs(voy(f,h)))
for n,X in [(k,tab(pairs(v))) for k,v in TX.items()]+list(VT.items()):
    T,A,B=X;s,m1,p1,m2,p2=test(T,1000 if len(A)<11 else 200);_,a,b=best(T);g=lambda A,a:"".join(x for x,k in zip(A,a) if k)+"|"+"".join(x for x,k in zip(A,a) if not k)
    print(f"{n:11s} N{int(T.sum()):6d} {T.shape} MI {mi(T):.4f} bits, G/N bias {(T.shape[0]-1)*(T.shape[1]-1)/2/np.log(2)/T.sum():.4f} | share {s:.3f} | their null {m1:.2f} p {p1:.3f} | fair null {m2:.2f} p {p2:.3f} | {g(A,a)} -> {g(B,b)}",flush=True)
print("sizes",{k:(v[0].shape,int(v[0].sum())) for k,v in VT.items()})
VOW=set("aeiou")
def red(p,mode,K,J,N,rT=None):
    p=[p[i] for i in R.choice(len(p),min(N,len(p)),replace=False)]
    if mode=="full": return p
    ca=[x for x,_ in Counter(a for a,_ in p).most_common()];cb=[x for x,_ in Counter(b for _,b in p).most_common()]
    if mode=="top": A=set(ca[:K]);B=set(cb[:J]);return [(a,b) for a,b in p if a in A and b in B]
    def merge(L,k):
        L=list(R.permutation(L));m={x:i for i,x in enumerate(L[:k])};m.update({x:int(R.integers(k)) for x in L[k:]});return m
    def cls(L,k):
        v=[x for x in L if x in VOW];c=[x for x in L if x not in VOW];kv=min(len(v),max(2,round(k*.4)));kc=min(k-kv,len(c));m=merge(v,kv);m.update({x:i+kv for x,i in merge(c,kc).items()});return m
    if mode=="random merge": a=merge(ca,K);b=merge(cb,J)
    if mode=="same merge": a=b=merge(sorted(set(ca)|set(cb)),J)
    if mode=="class merge": a=cls(ca,K);b=cls(cb,J)
    return [(chr(65+a[x]),chr(65+b[y])) for x,y in p]
print("2 power: verse cut to Voynich size. share of 25 reductions with p<.05 under their null / fair null (100 draws each)",flush=True)
for vn in("ZL1","ZL2","ZL3"):
    (K,J),N=VT[vn][0].shape,int(VT[vn][0].sum())
    for mode in("full","top","class merge","same merge","random merge"):
        for n in("Vergil","Ovid","Macer","Aegidius"):
            p=pairs(UN[n]);o=[]
            for _ in range(25): o.append(test(tab(red(p,mode,K,J,N))[0],100))
            o=np.array(o);print(f"{vn} {K}x{J} N{min(N,len(p))} {mode:13s} {n:9s} share {o[:,0].mean():.2f} null {o[:,1].mean():.2f}/{o[:,3].mean():.2f} power {(o[:,2]<.05).mean():.2f}/{(o[:,4]<.05).mean():.2f}",flush=True)
    print(round(time.time()-t0),"s")
