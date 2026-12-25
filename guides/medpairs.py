"""Added after seeing medvoy's first practice rows, for explanation only: what are the agreed but 'wrong' words? Spelling variants, or real mistakes?"""
from medvoy import *
if __name__=="__main__":
    with Pool(int(sys.argv[1])) as p:
        for h in("castilian_chirino_espejo_menor_dano_medicina","castilian_lapidario_alfonso_x","latin_herbarium_egerton747","latin_platearius_practica"):
            B=lang(h.split("_")[0]); G=S([x for a,v in B.items() if a!=h for x in v],220); H,K=disguise(cut(B[h],21700),7); o=[]
            for k,q in enumerate(halves(H,500)): T=S(q,130); R=full(T,G,p,seed=k+1,islands=8,n0=40); o.append({w:G.names[j] for w,j in zip(T.names,R[0][1])})
            a,b=o; W=[w for w in list(a)[:110] if w in b and a[w]==b[w]]; g=set(G.names); bad=[(K[w],a[w]) for w in W if K[w]!=a[w]]
            print(h,"agreed",len(W),"right",len(W)-len(bad),"\n   true spelling not in guide list:",[x for x in bad if x[0] not in g],"\n   in guide list:",[x for x in bad if x[0] in g],flush=True)
