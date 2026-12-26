"""No AI: do lines close together share signs more than lines farther apart on the same page? Body lines only (paragraph's first and last lines left out).
Score per sign: sum over neighbor pairs of (rate_i - page mean)(rate_j - page mean), against 2000 shuffles of the page's body lines."""
import json,numpy as np,sys
r=np.random.default_rng(5); up={"C":"ch","S":"sh","T":"cth","K":"ckh","P":"cph","F":"cfh"}
def lines(t,kind=None):
    j=json.load(open(f"tinyai/{t}.json")); O=[]
    for n,L in j["PG"]:
        if kind and j["meta"][n].get("L")!=kind: continue
        b=[(i,l) for i,(l,a,e) in enumerate(L) if not a and not e and len(l)>=4]
        if len(b)>=6: O.append(b)
    return O
def corr(O,f,R=1000,lag=1):
    """f: words of a line -> matrix row; correlation of neighbors about the page mean, z against shuffled lines"""
    X=[];P=[];s=0
    for b in O:
        x=np.array([f(l) for _,l in b],float); x-=x.mean(0); p=[(s+a,s+c) for a in range(len(b)) for c in range(a+1,len(b)) if b[c][0]-b[a][0]==lag]; X.append(x); P+=p; s+=len(b)
    Z=np.concatenate(X); P=np.array(P); v=(Z**2).mean(0); st=np.cumsum([0]+[len(x) for x in X]); sc=lambda Z:(Z[P[:,0]]*Z[P[:,1]]).mean(0)/v; o=sc(Z); N=[]
    for _ in range(R): q=np.concatenate([a+r.permutation(b-a) for a,b in zip(st[:-1],st[1:])]); N.append(sc(Z[q]))
    N=np.array(N); return o,N.mean(0),N.std(0),((N>=o).sum(0)+1)/(R+1),len(P)
if __name__=="__main__":
    for t,k in(("zl",None),("zl","A"),("zl","B"),("latin",None)):
        O=lines(t,k); S=sorted({c for b in O for _,l in b for w in l for c in w}); S=[c for c in S if sum(w.count(c) for b in O for _,l in b for w in l)>(250 if not k else 150)]
        # rate per word, line's last word left out (line-end habits)
        f=lambda l:[sum(w.count(c) for w in l[:-1])/(len(l)-1) for c in S]+[np.mean([len(w) for w in l[:-1]])]; o,m,s,p,n=corr(O,f); print("==",t,k or "all","pairs",n); z=(o-m)/s
        for i in np.argsort(-z): print(f"  {up.get((S+['word length'])[i],(S+['word length'])[i]) if t=='zl' else (S+['word length'])[i]}: r {o[i]-m[i]:+.3f} z {z[i]:.1f} p {p[i]:.3f}",end=";")
        print()
        g=lambda l:[sum(any(c in "CSTKPF" for c in w) for w in l[:-1])/(len(l)-1)]
        if t=="zl":
            for lag in(1,2,3,5): 
                o,m,s,p,n=corr(O,f,300,lag); z=(o-m)/s; print("  lag",lag,{up.get(c,c):(round(o[S.index(c)]-m[S.index(c)],3),round(z[S.index(c)],1)) for c in("d","S","T","K","k","t","q","o") if c in S},"mean over signs",round((o-m)[:-1].mean(),3))
    # exact words again within 3 lines
    for t in("zl","latin"):
        O=lines(t); 
        def rep(O,d): return sum(len(set(b[a][1][:-1])&set(b[c][1][:-1])) for b in O for a in range(len(b)) for c in range(a+1,len(b)) if b[c][0]-b[a][0]==d)
        for d in(1,2,3):
            N=[rep([[(i,b[q][1]) for (i,_),q in zip(b,r.permutation(len(b)))] for b in O],d) for _ in range(300)]; print(t,"same word in lines",d,"apart:",rep(O,d),"shuffled lines",round(np.mean(N),1),"z",round((rep(O,d)-np.mean(N))/np.std(N),1))
