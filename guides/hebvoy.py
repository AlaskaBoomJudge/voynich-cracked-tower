"""Ancient Hebrew as the guide: does the Voynich match it as hidden Hebrew does? Rule: FUZZY_PROTOCOL.md"""
from votecheck import *
if __name__=="__main__":
    O=old("Hebrew"); KI=[x for x in O if x[0][:3] in("1KI","2KI")]; assert KI; G=S([x for x in O if x[0][:3] not in("1KI","2KI")],220); AG=autogroups("Hebrew"); print("guide words",G.n,flush=True)
    J=[("hidden Hebrew, Kings",cut(KI,21700)),("hidden modern Hebrew gospels",gospel("Hebrew",21700)),("hidden Turkish gospels",gospel("Turkish",21700)),("hidden Spanish gospels",gospel("Spanish",21700)),("Hebrew Kings, words shuffled",shuf(cut(KI,21700))),("Voynich ZL 23",vtext("ZL","23")),("Voynich IT 23",vtext("IT","23")),("Voynich ZL scribe 1",vtext("ZL","1")),("seam book 1",vtext("ZL","23",1)),("seam book 2",vtext("ZL","23",2)),("seam book 1 (IT)",vtext("IT","23",1)),("self-copying 1",made("data__controls__selfcitation__selfcite_seed1.txt",20000)),("self-copying 2",made("data__controls__selfcitation__selfcite_seed2.txt",20000))]
    with Pool(int(sys.argv[1])) as p:
        for nm,s in J:
            h,K=disguise(s,7); o=[]; E=[]
            for k,H in enumerate(halves(h,500)):
                T=S(H,130); R=full(T,G,p,seed=k+1,islands=8,n0=40); V=votes(T,G,R,AG); o.append({w:(G.names[j],max(c,key=c.get) if c else None) for w,j,c in zip(T.names,R[0][1],V)}); E.append(np.mean([K[w]==G.names[j] for w,j in list(zip(T.names,R[0][1]))[:100] if K[w] in G.names]) if "Hebrew" in nm else 0)
            a,b=o; W=[w for w in list(a)[:110] if w in b]; n=len(W); r=np.random.default_rng(0); t=f"{nm:30s} {n} words"
            for i,l in((0,"same word"),(1,"same group")):
                f=lambda q:np.mean([a[W[x]][i]==b[W[q[x]]][i]!=None for x in range(n)]); z=[f(np.concatenate([r.permutation(np.arange(k,min(k+12,n))) for k in range(0,n,12)])) for _ in range(1000)]; t+=f" | {l} {100*f(range(n)):.0f}% (luck {100*np.mean(z):.0f}, 99th {100*np.quantile(z,.99):.0f})"
            print(t+(f" | right word, each half {100*E[0]:.0f}% and {100*E[1]:.0f}%" if "Hebrew" in nm else ""),flush=True)
