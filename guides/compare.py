"""My counted word map against Merrill and Baum's published fastText one. Rules: COMPARE_PROTOCOL.md"""
from voyvote import *
from embmatch import emb
from scipy.stats import spearmanr,rankdata
V2=os.path.join(G_,"..","data/raw/voynich2vec") if "G_" in globals() else "../data/raw/voynich2vec"
def theirs(f):
    n=[];X=[]
    for l in open(os.path.join(V2,f),encoding="utf-8").read().split("\n")[1:]:
        q=l.rstrip().split(" ")
        if len(q)==101: n.append(q[0]); X.append([float(a) for a in q[1:]])
    return n,np.array(X)
def taka():
    out=[]
    for line in open(os.path.join(V2,"text16e6.evt"),encoding="latin_1").read().splitlines():
        m=re.match(r"^<(f.*?)\..*;H> +(\S.*)$",line)
        if not m: continue
        s=m[2]
        if re.search(r"\{&(\d|\.)+\}",s): continue
        s=s.replace("!","").replace("%",""); s=re.sub(r"([-=]?\{[^\{\}]+?\}){0,3}[-=]?\s*$","",s); s=re.sub(r"^(\{[^\{\}]+?\}){1,2}","",s); s=re.sub(r"[-=]\{[^\{\}]+?\}",".",s); s=re.sub(r"\{[^\{\}]+?\}","",s); s=re.sub(r"\.\{\\\}",".",s)
        out.append((m[1],[w for w in s.split(".") if w]))
    return out
def pages(L):
    o=[]
    for k,w in L:
        if not o or o[-1][0]!=k: o.append((k,[]))
        o[-1][1].extend(w)
    return o
def pieces(w,a=3,b=6): w="<"+w+">"; return {w[i:i+n] for n in range(a,b+1) for i in range(len(w)-n+1)}
LR0=.1
def ft(a):
    """fastText's skipgram, step by step as in its source: sub=letter pieces on or off"""
    L,sub,ep,seed=a[:4]; l0=a[4] if len(a)>4 else LR0; L=[(k,x+['</s>']) for k,x in L]; r=np.random.default_rng(seed); c=collections.Counter(w for _,x in L for w in x); V=[w for w,n in c.most_common() if n>=5]; ix={w:i for i,w in enumerate(V)}; pc={}; rows=[]
    for i,w in enumerate(V): rows.append(np.array([i]+([len(V)+pc.setdefault(g,len(pc)) for g in sorted(pieces(w)) if w!='</s>' and g!="<"+w+">"] if sub else [])))
    d=100; A=r.uniform(-1/d,1/d,(len(V)+len(pc),d)); O=np.zeros((len(V),d)); f=np.array([c[w] for w in V],float); N=f.sum(); fr=f/N; keep=np.sqrt(1e-4/fr)+1e-4/fr; neg=np.cumsum(f**.5); neg/=neg[-1]
    S_=[np.array([ix[w] for w in x if w in ix]) for _,x in L]; S_=[x for x in S_ if len(x)]; done=0; tot=N*ep
    for e in range(ep):
        for x in S_:
            lr=l0*(1-done/tot); done+=len(x); x=x[r.random(len(x))<keep[x]]; n=len(x)
            if n<2: continue
            b=r.integers(1,6,n)
            for t in range(n):
                ro=rows[x[t]]
                for u in range(max(0,t-b[t]),min(n,t+b[t]+1)):
                    if u==t: continue
                    y=x[u]; q=np.searchsorted(neg,r.random(5)); q=q[q!=y]; T=np.r_[y,q]; h=A[ro].mean(0); s=1/(1+np.exp(-O[T]@h)); g=-lr*s; g[0]+=lr; dh=g@O[T]; np.add.at(O,T,g[:,None]*h); A[ro]+=dh
    return V,np.array([A[q].mean(0) for q in rows])
def cos(X): X=X-X.mean(0); X=X/np.linalg.norm(X,axis=1,keepdims=True); return X@X.T
def pick(nX,W): n,X=nX; i={w:k for k,w in enumerate(n)}; return cos(X[[i[w] for w in W]])
def spell(W): P=[pieces(w) for w in W]; return np.array([[len(a&b)/len(a|b) for b in P] for a in P])
def mine(s,mn=5): c=collections.Counter(w for _,x in s for w in x); T,X=emb(s,sum(v>=mn for v in c.values()),25); return T.names,X
def nn(A,k=10): A=A.copy(); np.fill_diagonal(A,-9); return np.argsort(-A,1)[:,:k]
def bandperm(n,r,b=15): return np.concatenate([r.permutation(np.arange(k,min(k+b,n))) for k in range(0,n,b)])
def agree2(A,B,R=300):
    n=len(A); iu=np.triu_indices(n,1); a=nn(A); f=lambda q:np.mean([len(set(a[i])&set(x))/10 for i,x in enumerate(nn(B[np.ix_(q,q)]))]); g=lambda q:np.corrcoef(rankdata(A[iu]),rankdata(B[np.ix_(q,q)][iu]))[0,1]; r=np.random.default_rng(0); e=np.arange(n); z=[f(bandperm(n,r)) for _ in range(R//6)]; y=[g(bandperm(n,r)) for _ in range(R//6)]
    return f"nearest ten shared {100*f(e):.0f}% (luck {100*np.mean(z):.0f}, max {100*max(z):.0f}) | pair correlation {g(e):+.2f} (luck {np.mean(y):+.2f}, max {max(y):+.2f})"
def partial(A,B,C):
    iu=np.triu_indices(len(A),1); a,b,c=[rankdata(x[iu]) for x in(A,B,C)]; r=np.corrcoef([a,b,c]); return r[0,2],(r[0,1]-r[0,2]*r[1,2])/np.sqrt((1-r[0,2]**2)*(1-r[1,2]**2))
def auc(x,y): k=rankdata(x); n=y.sum(); return (k[y].sum()-n*(n+1)/2)/(n*(len(y)-n))
def groupscore(A,W,L):
    """W words, L word->set of groups"""
    P=[pieces(w,3,3) for w in W]; n=len(W); iu=np.triu_indices(n,1); far=np.array([not(P[i]&P[j]) for i,j in zip(*iu)]); same=np.array([[bool(L[a]&L[b]) for b in W] for a in W]); a=A[iu]; r=np.random.default_rng(0); o=[]
    for m in(np.ones(len(far),bool),far): v=auc(a[m],same[iu][m]); z=[auc(a[m],same[np.ix_(q,q)][iu][m]) for q in(bandperm(n,r) for _ in range(300))]; o.append((v,np.mean(z),np.quantile(z,.99)))
    return o
fm=lambda o:f"unlike spelling {100*o[1][0]:.0f}% (luck {100*o[1][1]:.0f}, 99th {100*o[1][2]:.0f}) | all pairs {100*o[0][0]:.0f}% (luck {100*o[0][1]:.0f}, 99th {100*o[0][2]:.0f})"
def shpage(L,seed):
    r=random.Random(seed); d=collections.defaultdict(list)
    for k,q in L: d[k]+=q
    for v in d.values(): r.shuffle(v)
    d={k:iter(v) for k,v in d.items()}; return [(k,[next(d[k]) for _ in q]) for k,q in L]
def shall(L,seed):
    r=random.Random(seed); w=[x for _,q in L for x in q]; r.shuffle(w); i=iter(w); return [(k,[next(i) for _ in q]) for k,q in L]
if __name__=="__main__":
    out=lambda *a:print(*a,flush=True); L=taka(); c=collections.Counter(w for _,x in L for w in x); t3,t2=theirs("voynich-3.vec"),theirs("voynich-2.vec"); tq=theirs("quran-vectors-vy.txt")
    out("their text:",sum(c.values()),"words,",len(c),"kinds,",sum(v>4 for v in c.values()),"used 5+ times; same vocabulary as voynich-3.vec:",set(w for w,v in c.items() if v>4)==set(t3[0])-{"</s>"})
    W=[w for w,v in c.most_common() if v>=12]; M=mine(pages(L)); ML=mine(L); 
    with Pool(int(sys.argv[1])) as p:
        TX=[(l,cut(books(bible(l),lambda b:b in NT),37000)) for l in("Latin","German","Italian")]; J={("V","their recipe",i):(L,1,5,i) for i in(1,2)}; J["V","without spelling",1]=(L,0,5,1); J["V","their recipe 50 passes",1]=(L,1,50,1); J["V","without spelling 50 passes",1]=(L,0,50,1); 
        for i in(1,2): J["V","their recipe, shuffled over the book",i]=(shall(L,i),1,5,i); J["V","their recipe, shuffled inside pages",i]=(shpage(L,i),1,5,i)
        J["V","their recipe 20 passes",1]=(L,1,20,1); J["V","without spelling 20 passes",1]=(L,0,20,1); J["V","without spelling 20, shuffled inside pages",1]=(shpage(L,1),0,20,1)
        for l,s in TX:
            for nm,sb,e in(("their recipe",1,5),("without spelling",0,5),("their recipe 50 passes",1,50),("without spelling 50 passes",0,50),("their recipe 20 passes",1,20),("without spelling 20 passes",0,20)): J[l,nm,1]=(s,sb,e,1)
            J[l,"their recipe, shuffled in chapters",1]=(shuf(s,1),1,5,1); J[l,"without spelling 20, shuffled in chapters",1]=(shuf(s,1),0,20,1)
        R=dict(zip(J,p.map(ft,list(J.values()),chunksize=1)))
    A={"mine":pick(M,W),"mine, shuffled inside pages":pick(mine(pages(shpage(L,1))),W),"mine, shuffled over the book":pick(mine(pages(shall(L,1))),W),"mine, lines kept apart":pick(ML,W),"theirs":pick(t3,W),"theirs, 2-letter pieces":pick(t2,W),"theirs, quran copy":pick(tq,W),"spelling alone":spell(W)}
    for k,v in R.items():
        if k[0]=="V": A[f"rebuilt: {k[1]} #{k[2]}"]=pick(v,W)
    out(f"\n== 1 and 3. Agreement with their published map, {len(W)} words")
    for k in A:
        if k!="theirs": out(f"{k:46s} {agree2(A['theirs'],A[k])}")
    out("\n== Agreement with mine")
    for k in A:
        if k not in("mine","theirs"): out(f"{k:46s} {agree2(A['mine'],A[k])}")
    out("\n== 2. correlation with spelling | correlation with my company map once spelling is taken out")
    for k in A:
        if k!="spelling alone": s,q=partial(A[k],A["mine"],A["spelling alone"]); out(f"{k:46s} {s:+.2f} | {q:+.2f}")
    out("\n== nearest five"); 
    for w in("daiin","chedy","qokeey","ol","aiin","chol","shedy","otaiin","dar","chor"):
        i=W.index(w); out(f"{w:8s} theirs: {' '.join(W[j] for j in nn(A['theirs'],5)[i])} | mine: {' '.join(W[j] for j in nn(A['mine'],5)[i])}")
    out("\n== 4. Known answers at 37,000 words")
    for l,s in TX:
        LL={w:set(g) for w,g in LAB[l].items()} if l in LAB else {w:set(g) for w,g in GR.LA.items()}; cc=collections.Counter(w for _,x in s for w in x); w_=[w for w,v in cc.most_common() if v>=12 and w in LL]; out(f"{l}: {len(w_)} words with a known group"); m=mine(s)
        for k,a in [("mine",pick(m,w_)),("mine, shuffled in chapters",pick(mine(shuf(s,1)),w_)),("spelling alone",spell(w_))]+[(k[1],pick(v,w_)) for k,v in R.items() if k[0]==l]: out(f"   {k:30s} {fm(groupscore(a,w_,LL))}")
    out("\n== 5. Their Latin Bible model")
    tb=theirs("bibleLatin.vec"); txt=open(os.path.join(V2,"bibleLatin.txt"),encoding="utf-8",errors="replace").read(); s=[(i,re.findall(r"\w+|[^\w\s]",x)) for i,x in enumerate(txt.split("\n")) if x.strip()]; cc=collections.Counter(w for _,x in s for w in x); hv=set(tb[0]); LL={}; w_=[]
    nm_=lambda w:w.lower().replace("j","i").replace("v","u")
    seen=set()
    for w,v in cc.most_common():
        if v>=12 and w in hv and nm_(w) in GR.LA and nm_(w) not in seen: seen.add(nm_(w)); w_.append(w); LL[w]=set(GR.LA[nm_(w)])
    out(f"{sum(cc.values())} words of text, {len(w_)} with a known group"); T,X=emb(s,max(cc[w]>=0 for w in w_) and 3000,25); w_=[w for w in w_ if w in set(T.names)]
    for k,a in(("mine",pick((T.names,X),w_)),("theirs",pick(tb,w_)),("spelling alone",spell(w_))): out(f"   {k:30s} {fm(groupscore(a,w_,LL))}")
    np.savez(os.path.join("compare_maps.npz"),W=np.array(W),theirs=A["theirs"],mine=A["mine"],spell=A["spelling alone"])
