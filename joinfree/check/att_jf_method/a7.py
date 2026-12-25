"""A: is jf.py right? Compare its expected counts and spread with a slow reshuffle, check hidden cells never leak, and see how z behaves on texts with no order."""
import jftexts as J, jf, numpy as np, random, collections
from multiprocessing import Pool
def slow():
    L=J.VO["ZL","23"][:700]; H=jf.halves(L,500,2000); P=jf.pairs(H[0],"join"); c=collections.Counter(w for l in L for w in l); V=[w for w,_ in c.most_common(60)]; ix={w:i for i,w in enumerate(V)}; h=jf.Half(P,ix,60)
    g=collections.defaultdict(list)
    for i,(a,b,k) in enumerate(P): g[k].append(i)
    r=random.Random(1); S=np.zeros((60,60)); S2=S.copy(); n=1500
    for _ in range(n):
        O=np.zeros((60,60))
        for v in g.values():
            if len(v)<2: continue
            b=[P[i][1] for i in v]; r.shuffle(b)
            for i,y in zip(v,b):
                x=P[i][0]
                if x in ix and y in ix: O[ix[x],ix[y]]+=1
        S+=O; S2+=O*O
    m=S/n; v=S2/n-m*m; q=h.E[:60,:60]>.3
    rng=np.random.default_rng(0); D=np.mean([h.D(rng) for _ in range(400)],0)
    print(f"expected count: largest gap {abs(m-h.E[:60,:60]).max():.3f}; spread, slow/formula, cells with expected >0.3: {np.median(v[q]/h.V[:60,:60][q]):.3f}; mean of fast reshuffle {abs(D).max():.3f}")
def z(k):
    o=[]
    X=J.lseam(J.VO["ZL","23"],4000+k); r=jf.run(X,perms=60); return r["z"]
if __name__=="__main__":
    slow()
    with Pool(5) as p: Z=np.array(p.map(z,range(20)))
    print("20 fresh no-language texts: repeat z mean %.2f sd %.2f max %.1f | groups(8) z mean %.2f sd %.2f max %.1f"%(Z[:,0].mean(),Z[:,0].std(),Z[:,0].max(),Z[:,3].mean(),Z[:,3].std(),Z[:,3].max()))
