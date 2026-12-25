from load import *
def col(cols,K=1000,d=1,win=None):
    w=[x for c in cols for x in c]; g=np.repeat(np.arange(len(cols)),[len(c) for c in cols]); pos=np.concatenate([np.arange(len(c)) for c in cols])
    i=np.flatnonzero(g[:-d]==g[d:]); c,k=codes(w); G=g if win is None else codes(list(zip(g,pos//win)))[0]
    def s(q): a=c[q]; v=a[i].astype(np.int64)*k+a[i+d]; u=np.unique(v[a[i]!=a[i+d]],return_counts=True)[1]; return (u*(u-1)//2).sum()
    o=np.argsort(G,kind="stable"); t=s(np.arange(len(w)))
    # shuffle inside sorted groups G (groups are contiguous)
    N=np.array([s(shuf(G,len(w))) for _ in range(K)]); return t,N.mean(),(t-N.mean())/N.std(),(1+(N>=t).sum())/(K+1),len(w)
if __name__=="__main__":
    fm=lambda r:"seen %d mean %.1f z %.1f p %.4f n %d"%r
    for t,f in(("ZL",ZL),("IT",IT)):
        for h in("23","2","3","1"):
            P=voy(f,h); c=lambda P,k,top=False:[[l[0][k] for l in p if (top or not l[1]) and len(l[0])>3] for p in P]
            print(t,h,"| base",fm(col(c(P,0)))); print("    with top lines",fm(col(c(P,0,True)))); print("    shuffle in windows of 6",fm(col(c(P,0),win=6)))
            print("    2 apart",fm(col(c(P,0),d=2))," 3 apart",fm(col(c(P,0),d=3)))
            for k in(1,2,3,-2,-1): print("    word",k,fm(col(c(P,k),300)),flush=True)
            Q=voy2(f,h); print("    unreadables kept in place, unique",fm(col([[l[0][0] if not set("?@")&set(l[0][0]) else f"?{i}.{j}" for j,l in enumerate(p) if not l[1]] for i,p in enumerate(Q)])))
    P=voy(ZL,"23"); C=[[l[0][0] for l in p if not l[1] and len(l[0])>3] for p in P]; D={}
    for i,p in enumerate(C):
        for a,b in zip(p,p[1:]):
            if a!=b: D.setdefault((a,b),[]).append(i)
    X=sorted(((len(v),k,v) for k,v in D.items() if len(v)>1),reverse=True); print("repeated pairs",len(X)); print("\n".join(map(str,X[:40])))
    print("same-page repeats",sum(len(v)-len(set(v)) for _,_,v in X),"of",sum(len(v)-1 for _,_,v in X)); W=Counter(x for p in C for x in p); print("column tokens",sum(W.values()),"types",len(W),W.most_common(20))
