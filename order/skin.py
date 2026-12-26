from lib import *
G=groups(); s=G["plants A, scribe 1"]; ks=list(s); nm=["|".join(sorted({str(key(n)[0]) for n,_ in s[k]},key=int)) for k in ks]; rng=np.random.default_rng(4); ix=[nm.index(x) for x in("9|16","10|15","35|38","36|37")]; n=len(ks); q=np.array([k[0] for k in ks])
for kind in("words","pairs","threes"):
    S=matrix([[l for _,p in s[k] for l in p] for k in ks],kind); f=lambda i:S[np.ix_(i,i)][np.triu_indices(4,1)].mean(); v=f(ix); c=[f(rng.permutation(n)[:4]) for _ in range(20000)]
    qs=[[i for i in range(n) if q[i]==x] for x in set(q)]; qs=[a for a in qs if len(a)>1]; d=[]
    for _ in range(20000): a,b=rng.choice(len(qs),2,replace=False); d.append(f(np.r_[rng.permutation(qs[a])[:2],rng.permutation(qs[b])[:2]]))
    print(kind,"all six links %+.3f, chance %.4f; against two sheets each from any two quires %.4f"%(v,np.mean(np.array(c)>=v),np.mean(np.array(d)>=v)),dict((f"{nm[a]}~{nm[b]}",round(float(S[a,b]),2)) for a,b in itertools.combinations(ix,2)),"| 28|29 to the four %+.2f"%S[nm.index("28|29"),ix].mean())
