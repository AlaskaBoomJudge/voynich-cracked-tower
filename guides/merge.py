from ruler import *
from scipy.special import gammaln
def ctx(s,names,F=300):
    W=[]; sec=[]
    for i,(_,x) in enumerate(s): W+=x; sec+=[i]*len(x)
    sec=np.array(sec); fr=[w for w,_ in collections.Counter(W).most_common(F)]; fi={w:i for i,w in enumerate(fr)}; ni={w:i for i,w in enumerate(names)}; a=np.array([ni.get(w,-1) for w in W]); f=np.array([fi.get(w,F) for w in W]); M=np.zeros((len(names),2,F+1))
    for k,(u,v) in enumerate(((slice(None,-1),slice(1,None)),(slice(1,None),slice(None,-1)))): ok=(sec[u]==sec[v])&(a[u]>=0); np.add.at(M,(a[u][ok],k,f[v][ok]),1)
    return M
def fitconc(M):
    """strength of the prior: how much words' neighbours differ from the average, fitted on the words themselves"""
    bg=(M.sum(0)+.5)/(M.sum(0)+.5).sum(1,keepdims=True); best=max((sum(dm(M[i],bg,c) for i in range(len(M))),c) for c in(3,10,30,100,300,1000,3000)); return bg,best[1]
def dm(x,bg,c): return float((gammaln(c)-gammaln(c+x.sum(1))+(gammaln(x+c*bg)-gammaln(c*bg)).sum(1)).sum())
def evidence(M,I,J,bg,c): return np.array([(dm(M[i]+M[j],bg,c)-dm(M[i],bg,c)-dm(M[j],bg,c))/np.log(2) for i,j in zip(I,J)])
def apply(s,pairs): 
    r={}
    def f(w):
        while w in r: w=r[w]
        return w
    for a,b in pairs:
        a,b=f(a),f(b)
        if a!=b: r[b]=a
    return [(i,[f(w) for w in x]) for i,x in s]
if __name__=="__main__":
    with Pool(int(sys.argv[1])) as p:
        g=S(pl()+P("celsus*.tess")+ISI(),220)
        for n in(38000,20000):
            t=cut(P("columella*.tess"),n); s,k=disguise(t,7,300); c=collections.Counter(w for _,x in s for w in x); names=[w for w,v in c.most_common() if v>=8]; M=ctx(s,names); bg,cc=fitconc(M); inv=collections.defaultdict(list)
            for i,w in enumerate(names): inv[k[w]].append(i)
            true=[v for v in inv.values() if len(v)==2]; r=random.Random(1); dec=[]
            for a,b in true:  # decoys: another word about as common as the partner
                for _ in range(5):
                    q=min(max(b+r.randint(-6,6),0),len(names)-1)
                    if k[names[q]]!=k[names[a]]: dec.append((a,q))
            E=evidence(M,*zip(*true),bg,cc); D=evidence(M,*zip(*dec),bg,cc); fc=[min(c[names[a]],c[names[b]]) for a,b in true]
            print(f"\nColumella {n} words, 2 spellings; prior {cc}. true pairs {len(true)}, evidence>0: {np.mean(E>0):.2f}, >5 bits {np.mean(E>5):.2f}; decoys>0 {np.mean(D>0):.2f}, >5 {np.mean(D>5):.2f}; true pairs with 30+ uses of the rarer: >0 {np.mean(E[np.array(fc)>=30]>0):.2f}")
            # partner among ALL words: rank
            rk=[]
            for a,b in true[:60]: e=evidence(M,[a]*len(names),range(len(names)),bg,cc); e[a]=-1e9; rk.append(int((e>e[b]).sum()))
            print("  60 commonest: true partner is the best of all words in",sum(x==0 for x in rk),"| in the top 5",sum(x<5 for x in rk),"of",len(rk),flush=True)
            cand=true+dec; ev=np.r_[E,D]; pick=[(names[a],names[b]) for (a,b),e in sorted(zip(cand,ev),key=lambda z:-z[1]) if e>0]; same=lambda x,gw:k[x]==gw
            for nm,q in(("as is",s),("merged what the evidence picks from candidates",apply(s,pick)),("merged all true pairs",apply(s,[(names[a],names[b]) for a,b in true]))):
                T=S(q,130); R=full(T,g,p,islands=8); gs=set(g.names); sh=[k[x] in gs for x in T.names[:100]]; print(f"  {nm}: right {sum(k[x]==g.names[j] for x,j in zip(T.names[:100],R[0][1]))} of {sum(sh)} | {fmt(ruler(q,g,p))}",flush=True)
