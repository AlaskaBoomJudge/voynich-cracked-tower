from repractice import *
q=lag(CK["sheetstep"]); d=lag(pos); v=lambda k:[p[k] for p in pg]; S=CK["sheetstep"]
nu=[eq(v("leaf")),eq(S),eq(v("q")),eq(v("side"))]+[np.exp(-d/t) for t in(3,10,30)]
G=Design(g,v("h"),nu,[((T,k),None,((q%T==0)&(q>0))*1. if k=="same" else np.cos(2*np.pi*q/T)) for T in range(2,13) for k in("same","smooth")],N)
def one(a):
    T,c,s=a; r=np.random.default_rng([55,T,c,s]); u=np.sqrt(pp.TOT)[:,None]*(np.sqrt(c/100)*cyc(r,T,S,"regular")+np.sqrt(1-c/100)*nuis(r)); return T,c,G.test(draw(r,st,g,N,u),r,400)[0]
if __name__=="__main__":
    res=defaultdict(list)
    with Pool(3) as P:
        for T,c,p in P.imap(one,[(T,c,s) for T,c in((7,0),(4,100),(7,100),(4,50),(7,50),(12,100)) for s in range(40)]): res[T,c].append(p)
    for k,p in res.items(): print("setting per sheet, T",k[0],"share",k[1],"found %.2f"%np.mean(np.array(p)<=.05))
