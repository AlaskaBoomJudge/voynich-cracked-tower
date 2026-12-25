"""How many digit forms per slot before 90% of unseen running words fit?"""
from shape import *
def j(a):
    n,ws,K,D,sp=a; rng=random.Random(sp); c=Counter(ws); ty=sorted(c); rng.shuffle(ty); tr,te=ty[::2],ty[1::2]; m=sum(c[w] for w in tr); b=B(tr,[.5*c[w]/m+.5/len(tr) for w in tr],K,rng,D).fit(5); o=[b.obeys(w) for w in te]; return n,K,D,sum(c[w] for w,x in zip(te,o) if x)/sum(c[w] for w in te),np.mean(o)
if __name__=="__main__":
    C=corpora(); N=["VOYNICH 1","VOYNICH 2","VOYNICH 3","Chain of 3","Latin herbal","Hebrew text"]; J=[(n,C[n],K,D,s) for n in N for K in(3,4) for D in(9,18,27,40,60) for s in(1,2)]; R=defaultdict(list)
    with Pool(3) as p:
        for n,K,D,a,b in p.imap_unordered(j,J): R[n,K,D].append((a,b))
    print("unseen running words / distinct words obeying, by forms per slot (empty not counted)")
    for n in N:
        for K in(3,4): print(f"{n:<14}{K} slots "+"  ".join(f"{D}: {100*np.mean([x[0] for x in R[n,K,D]]):.0f}/{100*np.mean([x[1] for x in R[n,K,D]]):.0f}" for D in(9,18,27,40,60)))
