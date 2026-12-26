from lib import *
def it2a():
    """same pages, IT2a reading, running-text lines only"""
    P=defaultdict(list)
    for l in open("replication/IT2a-n.txt",encoding="latin-1"):
        m=re.match(r"<(f\w+)\.\d+\w*,.P\w>\s+(.*)",l)
        if not m: continue
        t=re.sub(r"<[-~]>",".",m[2]); t=re.sub(r"<.*?>","",t); t=re.sub(r"\[(.*?):.*?\]",r"\1",t); t=re.sub(r"@\d+;","*",t); t=re.sub(r"[{}'\s]","",t)
        for a,b in(("cth","T"),("ckh","K"),("cph","P"),("cfh","F"),("ch","C"),("sh","S")): t=t.replace(a,b)
        w=[x for x in re.split(r"[.,]",t) if x]
        if w: P[m[1]].append(w)
    return {g:{k:[(n,P[n]) for n,_ in ps if P.get(n)] for k,ps in s.items()} for g,s in groups().items()}
nm=lambda ps:"|".join(sorted({str(key(n)[0]) for n,_ in ps},key=int))
def norm(X): return X/(np.linalg.norm(X,axis=1,keepdims=True)+1e-12)
def table(U,kind):
    C=[feats(u,kind) for u in U]; V={k:i for i,k in enumerate(sorted({k for c in C for k in c}))}; X=np.zeros((len(C),len(V)))
    for i,c in enumerate(C):
        for k,v in c.items(): X[i,V[k]]=v
    return X
def sims(U):
    o={k:matrix(U,k) for k in("words","pairs","threes")}
    W=table(U,"words"); T3=table(U,"threes"); P=lambda X:X/X.sum(1,keepdims=True)
    def cosr(X): X=norm(P(X)); return X@X.T
    def tfidf(X): X=norm(P(X)*np.log((1+len(X))/(1+(X>0).sum(0)))); return X@X.T
    def jsd(X):
        X=P(X); H=lambda p:-(np.where(p>0,p*np.log2(np.where(p>0,p,1)),0)).sum(-1); return -np.array([[H((a+b)/2)-(H(a)+H(b))/2 for b in X] for a in X])
    def delta(X,n): X=P(X); X=X[:,np.argsort(-X.sum(0))[:n]]; Z=(X-X.mean(0))/(X.std(0)+1e-9); return -np.abs(Z[:,None]-Z[None]).mean(-1)
    def jac(X): B=(X>0)*1.; i=B@B.T; s=B.sum(1); return i/(s[:,None]+s-i)
    o.update({"words plain cosine":cosr(W),"words tf-idf":tfidf(W),"words JS":jsd(W),"words shared (Jaccard)":jac(W),"top 50 words, Delta":delta(W,50),"threes plain cosine":cosr(T3),"threes JS":jsd(T3)})
    return o
_P={}
def best(S):
    n=len(S)
    if n>7: return path(S)
    if n not in _P: _P[n]=np.array([p for p in itertools.permutations(range(n)) if p[0]<p[-1]])
    Q=_P[n]; return list(map(int,Q[S[Q[:,:-1],Q[:,1:]].sum(1).argmax()]))
def thin(U,n,rng):
    """n running words from each sheet: keep whole random lines until n words"""
    o=[]
    for u in U:
        L=[l for l in u if l]; k=rng.permutation(len(L)); s=[];c=0
        for i in k:
            s.append(L[i][:n-c]); c+=len(s[-1])
            if c>=n: break
        o.append(s)
    return o
