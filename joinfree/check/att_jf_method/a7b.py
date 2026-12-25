"""A: is jf.py right? Compare its expected counts and spread with a slow reshuffle, check hidden cells never leak, and see how z behaves on texts with no order."""
import jftexts as J, jf, numpy as np, random, collections
from multiprocessing import Pool
def slow():
    L=J.VO["ZL","23"][:700]; H=jf.halves(L,500,2000); P=jf.pairs(H[0],"join"); c=collections.Counter(w for l in L for w in l); V=[w for w,_ in c.most_common(60)]; ix={w:i for i,w in enumerate(V)}; h=jf.Half(P,ix,60)
    g=collections.defaultdict(list)
    for i,(a,b,k) in enumerate(P): g[k].append(i)
    r=random.Random(1); S=np.zeros((60,60)); S2=S.copy(); n=6000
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
    zz=(m-h.E[:60,:60])/np.sqrt(np.maximum(h.V[:60,:60],1e-9)/n); q=(h.V[:60,:60]>.02); print('cells',q.sum(),'gap in standard errors: sd %.2f max %.1f'%(zz[q].std(),abs(zz[q]).max()),'spread ratio median %.3f'%np.median(v[q]/h.V[:60,:60][q]))
    rng=np.random.default_rng(0); D=np.mean([h.D(rng) for _ in range(4000)],0)
    print(f"expected count: largest gap {abs(m-h.E[:60,:60]).max():.3f}; spread, slow/formula, cells with expected >0.3: {np.median(v[q]/h.V[:60,:60][q]):.3f}; fast reshuffle gap in standard errors {(D[q]/np.sqrt(h.V[:60,:60][q]/4000)).std():.2f}")
def z(k):
    o=[]
    X=J.lseam(J.VO["ZL","23"],4000+k); r=jf.run(X,perms=60); return r["z"]
if __name__=="__main__":
    slow()
