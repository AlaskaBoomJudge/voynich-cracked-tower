"""No words given at all. Take the matcher's searches, let them vote, and score by meaning group; then rank all guide words softly from that solution."""
from fuzzy import *
def vote(l,s,g,pool,K=130,M=220,islands=16,n0=60,seed=1):
    T=S(s,K); G=S(g,M); R=full(T,G,pool,seed=seed,islands=islands,n0=n0); return T,G,R
def soft(T,G,R,top=4):
    """average, over the best searches, of the gain from giving word i the partner j while the others stay"""
    Q=terms(T,G); L=linear(T,G); A=0
    for _,c in R[:top]: P=np.zeros(L.shape); P[np.arange(len(c)),c]=1; g=sum(A_@P@B.T+A_.T@P@B for A_,B in Q)+L; A=A+(g-g.max(1,keepdims=True))/g.std()
    return A
def judge(name,l,T,G,R,key,go):
    names=[key[x] for x in T.names]; gn=G.names; tr=[{j for j,x in enumerate(gn) if (w,x) in go} for w in names]; ok=[i for i in range(100) if tr[i]]; ch=[gn[j] for j in R[0][1]]; A=soft(T,G,R); o=np.argsort(-A,1); r=np.random.default_rng(0)
    def tops(o): return [round(100*np.mean([bool(set(o[i,:k])&tr[i]) for i in ok])) for k in(1,5,10)]
    luck=np.mean([tops(o[np.concatenate([r.permutation(np.arange(k,min(k+15,len(names)))) for k in range(0,len(names),15)])]) for _ in range(200)],0).round()
    gv=[]  # each search votes with its word's group
    L=LAB[l]; hit=[];lk=[]
    for i,w in enumerate(names):
        c=collections.Counter(x for _,q in R[:8] for x in GR.LA.get(gn[q[i]],())); gv.append(c.most_common(1)[0][0] if c else None)
    ix=[i for i,w in enumerate(names) if w in L]; v=np.mean([gv[i] in L[names[i]] for i in ix]); z=[]
    for _ in range(2000): p=np.concatenate([r.permutation(np.arange(k,min(k+15,len(names)))) for k in range(0,len(names),15)]); z.append(np.mean([gv[p[i]] in L[names[i]] for i in ix]))
    a,b=groupscore(l,names,ch); print(f"{name}: exact/best 5/best 10 {tops(o)} (luck {luck.tolist()}) | right group {a[0]}% (luck {a[1]}, 99th {a[2]}) | right kind {b[0]}% (luck {b[1]}, 99th {b[2]}) | group by vote {100*v:.0f}% (luck {100*np.mean(z):.0f}, 99th {100*np.quantile(z,.99):.0f})",flush=True); return gv,names
if __name__=="__main__":
    with Pool(int(sys.argv[1])) as p:
        for l in("Italian","German"):
            s,k=disguise(cut(books(bible(l),lambda b:b in NT),38000),7); go=goldof(l,"Latin")
            for nm,g in(("Old Testament",old("Latin")),("New Testament letters",books(bible("Latin"),lambda b:b not in OT and b not in NT))):
                T,G,R=vote(l,s,g,p); gv,names=judge(f"{l} from Latin {nm}",l,T,G,R,k,go); print("    ",", ".join(f"{w}: {x}" for w,x in list(zip(names,gv))[:40] if w in LAB[l]))
