"""Attack on part 1: (i) lead over the chain with many chains and splits, (ii) token-only search, (iii) numbers with several spellings per digit or damaged words"""
import sys; sys.path[:0]=["kabbalah/numbers","pixels","numerals"]
from shape import *
from gem import notation
def fitD(ws,D,seed=1):
    c=Counter(ws); n=len(ws); return B(list(c),[.5*v/n+.5/len(c) for v in c.values()],4,random.Random(seed),D).fit(3)
def homo(ws,k,N,seed,damage=0,skew=False):
    """numbers 1-9999 log-uniform in Voynich sign groups, k spellings for each digit, 0 = empty"""
    m=fitD(ws,9*k,seed); r=random.Random(seed); F=[]; c=Counter(ws)
    for f in m.F:
        f=sorted(f); r.shuffle(f); f=f[:9*k]; F.append([f[i::9] for i in range(9)])
    sg="".join(ws); o=[]
    for z in nat(N,seed):
        w="".join(r.choices(F[i][int(d)-1],[1/(q+1) if skew else 1 for q in range(len(F[i][int(d)-1]))])[0] for i,d in enumerate("%04d"%z) if d!="0" and F[i][int(d)-1])
        if r.random()<damage: i=r.randrange(len(w)); w=r.choice([w[:i]+w[i+1:],w[:i]+r.choice(sg)+w[i+1:],w[:i]+r.choice(sg)+w[i:]]) or w
        o.append(w)
    return o
def run(a):
    n,ws,K,D,sp,mix,kind=a; rng=random.Random(sp); c=Counter(ws); ty=sorted(c); rng.shuffle(ty); tr,te=ty[::2],ty[1::2]; m=sum(c[w] for w in tr); wt=[mix*c[w]/m+(1-mix)/len(tr) for w in tr]
    b=B(tr,wt,K,rng,D).fit(8 if D==9 else 5) if kind=="B" else A(tr,wt,[1,3,9,9],0,9,22,rng).fit()
    o=[b.obeys(w) for w in te]; return n,K,D,mix,kind,100*sum(c[w] for w,x in zip(te,o) if x)/sum(c[w] for w in te),100*np.mean(o)
if __name__=="__main__":
    V=voy(); w={h:[x for _,L in V[h] for l in L for x in l] for h in V}; J=[]; mode=sys.argv[1]
    print("words longer than 4 / 6 signs, %:",{h:(round(100*np.mean([len(x)>4 for x in w[h]]),1),round(100*np.mean([len(x)>6 for x in w[h]]),1)) for h in w}, "| all numbers 1-9999 mean length Hebrew %.2f Greek %.2f Roman %.2f; longest %d %d"%(np.mean([len(heb(i)) for i in range(1,10000)]),np.mean([len(grk(i)) for i in range(1,10000)]),np.mean([len(roman(i)) for i in range(1,10000)]),max(len(heb(i)) for i in range(1,10000)),max(len(grk(i)) for i in range(1,10000))))
    if mode=="lead":
        for h in "123":
            for s in range(11,17):
                ch=chain(w[h],len(w[h]),100*s+int(h))
                for K,kind,mix in((4,"A3",.5),(4,"B",.5),(5,"B",.5),(4,"B",1.0)): J+=[("VOYNICH "+h,w[h],K,9,s,mix,kind),("chain "+h,ch,K,9,s,mix,kind)]
    else:
        for h in "3":
            T={"VOYNICH "+h:w[h],"chain "+h:chain(w[h],len(w[h]),int(h))}
            for k,d,sk in((1,0,False),(1,.15,False),(2,0,False),(3,0,False),(3,.15,False),(3,0,True)): T[f"numbers {h}, {k} spellings{', uneven' if sk else ''}, {int(100*d)}% damaged"]=homo(w[h],k,len(w[h]),int(h),d,sk)
            J+=[(n,x,4,D,s,.5,"B") for n,x in T.items() for D in(9,18,27) for s in(1,2)]
            print({n:(len(set(x)),round(np.mean([len(z) for z in x]),2)) for n,x in T.items()})
    R=defaultdict(list)
    with Pool(1) as p:
        for r in p.imap_unordered(run,J): R[r[:5]].append(r[5:])
    for k in sorted(R,key=str): x=np.array(R[k]); print(k,"running %.1f (sd %.1f) distinct %.1f (sd %.1f) n=%d"%(x[:,0].mean(),x[:,0].std(),x[:,1].mean(),x[:,1].std(),len(x)))
