from ring import *
from multiprocessing import Pool
BOOK=["recut/texts/latin_clean.txt","recut/texts/german_clean.txt","data/raw/medieval_books/latin_herbarium_egerton747.txt","data/raw/medieval_books/castilian_macer_herbolario_ms.txt","data/raw/medieval_books/castilian_libros_saber_astronomia.txt","data/raw/medieval_books/italianmed_crescenzi_libro_sesto_orti_erbe_volgarizzamento.txt","data/raw/medieval_books/latin_viterbo_de_balneis.txt","data/raw/medieval_books/latin_trotula.txt"]
def tasks(g):
    f=2 if g=="all" else 1; T=[]
    for k,n in(("drift",24),("pagewise",14),("flat2",14),("two",14),("twonoisy",14),("gradient",24)): T+=[(g,"no",k,{},i) for i in range(n//f)]
    for b in BOOK: T+=[(g,"no",b,{},i) for i in range(4//f)]
    for b in["recut/texts/selfcopy_1.txt","recut/texts/selfcopy_2.txt","recut/texts/naibbe.txt"]: T+=[(g,"no",b,{},i) for i in range(4//f)]
    h="1" if g=="1A" else "23"; T+=[(g,"no",f"recut/texts/seam_ZL_{h}_{i+1}.txt",{},i) for i in range(6//f)]
    T+=[(g,"kinds","kinds",{},i) for i in range(4)]
    MV=[("page","in"),("irr","in"),("sheet","in"),("page","shuf"),("irr","shuf"),("sheet","shuf")]
    for kind,KK in(("wheel",(4,7,12,28)),("unrelated",(4,7,12))):
        for K in KK:
            for s in(.3,.5,.7,.9): T+=[(g,"yes",kind,dict(share=s,K=K,move=MV[i][0],order=MV[i][1]),i) for i in range(0,6,f)]
    return T
C={}
def run(t):
    import zlib
    g,cl,k,kw,i=t
    if g not in C: C[g]=Group("ZL",g)
    G=C[g]; r=np.random.default_rng(zlib.crc32(repr(t).encode()))
    try:
        if k=="kinds":
            H=np.zeros((G.n,len(G.V))); kd=[p["kind"] for p in G.P]; ks=sorted(set(kd)); U=rng_k=r.standard_normal((len(ks),6))[[ks.index(x) for x in kd]]; U=U-U.mean(0); U/=np.sqrt((U**2).sum(1).mean())+1e-9; V=r.standard_normal((G.n,6))/np.sqrt(6); H=np.sqrt(.7*G.T)*U@G.dirs(6,r).T+np.sqrt(.3*G.T)*V@G.dirs(6,r).T; a,b=G.draw(H,r); Z=G.Z
        elif "/" in k: a,b,Z=pour(G,words(k),r)
        else: a,b=G.make(k,r,**kw); Z=G.Z
        o=score(a,b,Z,G.sheets,r,cen=G.cen); return dict(g=g,cl=cl,k=k,i=i,**kw,ring=o["ring"],states=o["states"],Khat=o["K"])
    except Exception as e: return dict(g=g,cl=cl,k=k,i=i,**kw,err=repr(e))
if __name__=="__main__":
    done=set()
    if os.path.exists("practice.jsonl"): done={json.loads(l)["t"] for l in open("practice.jsonl",encoding="utf8")}
    T=[t for g in("1A","2B","23B","3B","all") for t in tasks(g) if repr(t) not in done]; print(len(T),flush=True)
    with Pool(3) as p,open("practice.jsonl","a",encoding="utf8") as f:
        for t,o in zip(T,p.imap(run,T)): f.write(json.dumps(dict(t=repr(t),**o))+"\n"); f.flush()
