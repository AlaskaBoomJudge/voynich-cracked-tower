"""Learned cut: is the middle tie just the join? The learned start or ending can be empty, so the join sign sits in the 'middle'.
Second word's middle shuffled within page and equal edges; then also within equal first and last sign of the word. Equal middles dropped."""
from attack import *
def go(c):
    T=Tok(get(c),"learned"); rng=np.random.default_rng(3); M=cap(T.m); raw=idx(T.m); i,j=T.pairs[1].T; o=[]
    for f in(0,1):
        st=idx([f"{p}|{a}|{e}"+(f"|{w[0]}|{w[-1]}" if f else "") for p,a,e,w in zip(T.page,T.a,T.e,T.w)])
        def g(q): k=raw[i]!=raw[q][j]; return mi(M[i][k],M[q][j][k],41)
        t=g(np.arange(T.n)); z=np.array([g(perm(st,rng)) for _ in range(200)]); o.append(f"{1000*(t-z.mean()):.0f}mb z{(t-z.mean())/z.std():.1f}")
    return f"{' '.join(map(str,c))[:44]:44s} edges held {o[0]} ; first and last sign held too {o[1]} ; empty start {np.mean([a=='' for a in T.a]):.2f} empty ending {np.mean([a=='' for a in T.e]):.2f}"
if __name__=="__main__":
    J=[("ZL",s,"-",0) for s in("s1","s2","s3")]+[(k,s,"Voynich",i) for k in("parts","copy") for s in("s2","s3") for i in(1,2)]+[("selfcite","s2","-",1)]+[("book","s2",b,.15) for b in("Latin herbal","Latin Bacon","Italian Crescenzi","Castilian Lilio","English gospels")]
    with Pool(4) as p, open("middles/attack/out.txt","a",encoding="utf8") as g:
        for s in p.imap(go,J): print(s,flush=True); g.write("seam "+s+"\n"); g.flush()
