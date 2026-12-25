import sys; sys.path.insert(0,"crazy/missing-clock/attack"); sys.dont_write_bytecode=True
import miss2 as A, clock2 as C, miss as M, numpy as np, random, collections,re
# holes per page uneven? against made books, not my simple fit
N4=lambda T,k:None
def hol(T):
    from scipy.stats import betabinom
    N=np.array([sum(len(l) for _,l in p["lines"]) for p in T]); S=[p["strat"] for p in T]; W=[x for p in T for _,l in p["lines"] for x in l]; o=[]
    for k in "ws":
        F=M.feats(W,k); X=M.counts(T,F,k); R=M.rates(X,N,S); e=R*N; v=((X-e)**2).sum(1)/(e*(1-R)).sum(1); nb=(e*(1-R)*N).sum(1)/(e*(1-R)).sum(1); K=(1/np.clip((v-1)/(nb-1),1e-4,.6)-1)[:,None]
        p0=betabinom.pmf(0,N[None],R*K,(1-R)*K); H=(X==0)-p0; h=H.sum(0)
        o+=[(h**2).sum()/(p0*(1-p0)).sum(), np.sign(1)*np.corrcoef(h[:-1],h[1:])[0,1], -np.log10(np.where(X==0,p0,1).min())]
    return np.array(o)

def run(n,T,K):
    pool=M.slots(T); c,_=M.tune(T,pool); r=random.Random(8); a=hol(T); Q=np.array([hol(M.fake(T,pool,c,r)) for _ in range(K)]); print(n,[(round(float(z),1),round(float(p),4)) for z,p in zip((a-Q.mean(0))/Q.std(0),((Q>=a).sum(0)+1)/(K+1))],flush=True)
print("scribe 1 layout; words uneven, neighbours, sharpest; signs same")
for s in("ZL","IT"): run(s,M.voy(s,"1"),1000)
T=M.voy("ZL","1")
for f in["recut/texts/%s.txt"%x for x in("selfcopy_1","selfcopy_2","naibbe","seam_ZL_1_1","seam_ZL_1_2")]+["data/raw/medieval_books/%s.txt"%x for x in("latin_herbarium_egerton747","latin_platearius_practica","latin_trotula","castilian_macer_herbolario_ms","italianmed_libro_dei_colori_sec15","latin_macer_floridus","castilian_chirino_espejo_menor_dano_medicina","latin_bacon_secretum_secretorum")]:
    try: t=open(f,encoding="utf8").read()
    except OSError: print("no",f); continue
    X=M.pour(t.split() if "recut" in f else M.book(f),T)
    if X: run(f[-35:],X,100)
