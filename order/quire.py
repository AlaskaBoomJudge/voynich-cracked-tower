"""plants A: are sheets bound in one quire more alike? And the four sheets Pelling linked by skin flaws."""
from lib import *
G=groups(); s=G["plants A, scribe 1"]; ks=list(s); nm=["|".join(sorted({str(key(n)[0]) for n,_ in s[k]},key=int)) for k in ks]; rng=np.random.default_rng(2)
for kind in("words","pairs","threes"):
    S=matrix([[l for _,p in s[k] for l in p] for k in ks],kind); n=len(ks); q=np.array([k[0] for k in ks]); same=(q[:,None]==q)&~np.eye(n,dtype=bool)
    v=S[same].mean()-S[~same&~np.eye(n,dtype=bool)].mean(); c=[]
    for _ in range(20000): p=rng.permutation(n); T=S[np.ix_(p,p)]; c.append(T[same].mean()-T[~same&~np.eye(n,dtype=bool)].mean())
    ix=[nm.index(x) for x in("9|16","10|15","35|38","36|37")]; f=lambda i:S[np.ix_(i[:2],i[2:])].mean(); w=f(ix); r=[]
    B=[i for i in range(n) if q[i]=="B"];E=[i for i in range(n) if q[i]=="E"]
    r=[f(list(rng.permutation(n)[:4])) for _ in range(20000)]
    print(f"{kind}: same quire minus other quires {v:+.3f}, chance {np.mean(np.array(c)>=v):.4f} | quire 2 pair with quire 5 pair {w:+.3f}, chance {np.mean(np.array(r)>=w):.4f}; all four cells",np.round(S[np.ix_(ix[:2],ix[2:])],2).tolist(),"ranks of each partner",[int(1+sum(S[a,j]>S[a,b] for j in range(n) if j!=a)) for a in ix[:2] for b in ix[2:]],"of 23")
