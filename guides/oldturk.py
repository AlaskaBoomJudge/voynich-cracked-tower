"""Old Turkish both ways round. Rule: FUZZY_PROTOCOL.md"""
from votecheck import *
from ruler import gnorm
OT=os.path.join("..","data","raw","old_turkish")
def ot(f): return gnorm(open(os.path.join(OT,f),encoding="utf-8").read())
def row(nm,s,G,p,same=False):
    h,K=disguise(s,7); o=[]; E=[]
    for k,H in enumerate(halves(h,500)):
        T=S(H,130); R=full(T,G,p,seed=k+1,islands=8,n0=40); o.append({w:G.names[j] for w,j in zip(T.names,R[0][1])}); q=[K[w]==G.names[j] for w,j in list(zip(T.names,R[0][1]))[:100] if K[w] in G.names]; E.append((sum(q),len(q)))
    a,b=o; W=[w for w in list(a)[:110] if w in b]; n=len(W); r=np.random.default_rng(0); f=lambda q:np.mean([a[W[x]]==b[W[q[x]]] for x in range(n)]); z=[f(np.concatenate([r.permutation(np.arange(k,min(k+12,n))) for k in range(0,n,12)])) for _ in range(1000)]
    print(f"{nm:34s} {n} words | same word in both halves {100*f(range(n)):.0f}% (luck {100*np.mean(z):.0f}, 99th {100*np.quantile(z,.99):.0f})"+(f" | right word {E[0][0]} of {E[0][1]} and {E[1][0]} of {E[1][1]}" if same else ""),flush=True)
if __name__=="__main__":
    D,V,Y=[ot(f"turkish_{x}.txt") for x in("dede_korkut_dresden","dede_korkut_vatican","yunus_emre_ilahiler")]; print("words",len(D),len(V),len(Y),collections.Counter(D).most_common(15),flush=True)
    M=S(old("Turkish"),220); O=S(lines(D,250)+lines(V,250)+lines(Y,250),220); TG=gospel("Turkish",21700)
    with Pool(int(sys.argv[1])) as p:
        print("== guide: modern Turkish Old Testament",flush=True); row("hidden Dede Korkut",lines(D[:21700],250),M,p,True)
        print("== guide: Dede Korkut and Yunus Emre",flush=True)
        for nm,s,t in(("hidden modern Turkish gospels",TG,True),("hidden Spanish gospels",gospel("Spanish",21700),False),("Voynich ZL 23",vtext("ZL","23"),False),("Voynich IT 23",vtext("IT","23"),False),("seam book 1",vtext("ZL","23",1),False),("seam book 1 (IT)",vtext("IT","23",1),False)): row(nm,s,O,p,t)
