from embmatch import *
def autogold(l):
    if l=="Latin": return None
    A,B=gbible(l),bible("Latin"); V=[k for k in A if k in B]; N=len(V); ta={w for w,_ in collections.Counter(w for k in V for w in A[k]).most_common(400)}; tb={w for w,_ in collections.Counter(w for k in V for w in B[k]).most_common(400)}; ca=collections.Counter();cb=collections.Counter();j=collections.Counter()
    for k in V: x,y=set(A[k])&ta,set(B[k])&tb; ca.update(x);cb.update(y);j.update((p,q) for p in x for q in y)
    d=collections.defaultdict(list); e=collections.defaultdict(list)
    for (x,y),n in j.items():
        if n*N>1.5*ca[x]*cb[y]: v=2*n/(ca[x]+cb[y]); d[x].append((v,y)); e[y].append((v,x))
    g=collections.defaultdict(set)
    for x,l_ in d.items(): g[x]|={y for v,y in sorted(l_,reverse=True)[:3] if v>.15}
    for y,l_ in e.items():
        for v,x in sorted(l_,reverse=True)[:3]:
            if v>.15: g[x].add(y)
    return g
def unit(X): return X/np.linalg.norm(X,axis=1,keepdims=True)
def rot(X,Y): u,_,v=np.linalg.svd(X.T@Y); return u@v
def white(X,r=.1): C=X.T@X/len(X); w,v=np.linalg.eigh(C); return v@np.diag((w+r*w.mean())**-.25)@v.T
def ladder(X,Y,I,J,how):
    if how>=2: X=unit(X-X.mean(0)); Y=unit(Y-Y.mean(0))
    if how>=3: X=unit(X@white(X)); Y=unit(Y@white(Y))
    if how==4: a=X[I]; W=np.linalg.solve(a.T@a+3*np.eye(a.shape[1]),a.T@Y[J]); X=X@W
    elif how>=1: X=X@rot(X[I],Y[J])
    M=unit(X)@unit(Y).T
    if how==5: k=8; a=np.sort(M,1)[:,-k:].mean(1); b=np.sort(M,0)[-k:].mean(0); M=2*M-a[:,None]-b[None]
    return M
NAME={0:"as they come",1:"rotated",2:"+ centred, equal length",3:"+ stretched evenly",4:"any linear reshaping",5:"rotated, stretched, hubs corrected"}
if __name__=="__main__":
    for l in("Latin","Italian","German","Hungarian","Korean"):
        g=autogold(l); A,B=gbible(l),gbible("Latin"); order=sorted({k.split(".")[0] for k in B}); r=random.Random(4); r.shuffle(order); ha,hb=set(order[::2]),set(order[1::2])
        for n in(10000,20000,40000,200000):
            T,X=emb(cut(books(A,lambda b:b in ha),n),300,50); G,Y=emb(cut(books(B,lambda b:b in hb),n),300,50); gi={w:i for i,w in enumerate(G.names)}; tr={i:{gi[y] for y in ({w} if g is None else g.get(w,())) if y in gi} for i,w in enumerate(T.names)}; ok=[i for i in tr if tr[i]]; out={h:[] for h in NAME}; D1=D2=0
            for q in range(6):
                r=random.Random(q); r.shuffle(ok); c=len(ok)*2//3; used=set();I=[];J=[]
                for i in ok[:c]:
                    f=[j for j in sorted(tr[i]) if j not in used]
                    if f: I.append(i);J.append(f[0]);used.add(f[0])
                for h in NAME:
                    M=ladder(X,Y,I,J,h); o=np.argsort(-M,1); out[h].append((np.mean([o[i,0] in tr[i] for i in ok[c:]]),np.mean([bool(set(o[i,:10])&tr[i]) for i in ok[c:]])))
            luck=np.mean([len(tr[i])/len(G.names) for i in ok]); u=np.triu_indices(len(I),1); f=lambda Z,ix:(unit(Z)@unit(Z).T)[np.ix_(ix,ix)][u]; print(f"{l:9s} {n:6d} words a side, {len(ok)} pairs, closeness agrees r {np.corrcoef(f(X,I),f(Y,J))[0,1]:.2f}, luck first {100*luck:.0f}% | first / in best 10: "+"; ".join(f"{NAME[h]} {100*np.mean(out[h],0)[0]:.0f}/{100*np.mean(out[h],0)[1]:.0f}" for h in NAME),flush=True)
