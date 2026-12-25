from fuzzy import *
class V_: pass
def emb(s,K,d,wide=5,ctx=400):
    T=S(s,K); names=T.names; an=S(s,ctx).names; M,E,_=feats(s,names,an,wide); X=np.maximum(np.log((M+.5)/(E+.5)),-1.5); X*= (M/(M+3)); U,sv,_=np.linalg.svd(X,full_matrices=False); return T,U[:,:d]*np.sqrt(sv[:d])
def close(X,how):
    if how=="cosine": Z=X/np.linalg.norm(X,axis=1,keepdims=True); A=Z@Z.T
    elif how=="dot product": A=X@X.T
    elif how=="L2 (Euclid)": A=-np.sqrt(((X[:,None]-X[None])**2).sum(2))
    else: A=-np.abs(X[:,None]-X[None]).sum(2)
    o=~np.eye(len(A),dtype=bool); A=(A-A[o].mean())/A[o].std(); np.fill_diagonal(A,0); return A
def one(a):
    A,B,L,w,seed,n0=a; rng=np.random.default_rng(seed); K=len(A); Q=[(A,B)]; best=[]
    # maximise w*<A, P B P'> + L ; squared closeness term dropped into the linear part
    L2=L-.5*w*((A**2).sum(1)[:,None]*0)
    for s in range(n0): c,v=solve(Q,L2,start(L2,rng,rng.choice([1.,2.,4.])),it=40,w=w); best.append((v,tuple(c)))
    best=sorted(set(best),reverse=True)[:3]; out=[anneal([(w*A,B)],L2,np.array(c),rng,6000) for _,c in best]; return max(out,key=lambda z:z[0])
def run_emb(s,g,how,d,pool,K=100,M=160,w=.35,islands=8,n0=30):
    T,X=emb(s,K,d); G,Y=emb(g,M,d); A,B=close(X,how),close(Y,how); L=linear(T,G); R=sorted(pool.map(one,[(A,B,L,w,i,n0) for i in range(islands)],chunksize=1),key=lambda z:-z[0]); return T,G,R
def rate(T,G,R,ok): 
    gs=set(G.names); sh=sum(any(ok(x,q) for q in gs) for x in T.names[:100]); return f"{sum(ok(x,G.names[j]) for x,j in zip(T.names[:100],R[0][1]))} of {sh}"
if __name__=="__main__":
    HW=["cosine","dot product","L2 (Euclid)","L1 (Manhattan)"]
    with Pool(int(sys.argv[1])) as p:
        g=guideset("others"); t=target(38000); same=lambda x,q:x==q; print("tuning on Pliny 21-25, guide other authors",flush=True); best={}
        for how in HW:
            for d in(10,25,60):
                for w in(.35,1.):
                    T,G,R=run_emb(t,g,how,d,p,w=w,islands=8,n0=20); n=int(rate(T,G,R,same).split()[0]); best[how]=max(best.get(how,(-1,)),(n,d,w)); print(f"  {how:15s} d {d} w {w}: {rate(T,G,R,same)}",flush=True)
        J=[("Columella from nature books",cut(P("columella*.tess"),38000),pl()+P("celsus*.tess")+ISI(),same,None),("Livy from nature books",cut(P("exam/livy*part.1*.tess"),38000),pl()+P("celsus*.tess")+P("columella*.tess"),same,None)]
        for l in("Italian","German"): go=goldof(l,"Latin"); J.append((f"{l} from Latin",cut(books(bible(l),lambda b:b in NT),38000),old("Latin"),(lambda x,q,go=go:(x,q) in go),l))
        for nm,s,g,ok,l in J:
            for how in HW:
                _,d,w=best[how]; T,G,R=run_emb(s,g,how,d,p,w=w); print(f"{nm:28s} {how:15s} right {rate(T,G,R,ok)}"+(f" | right group {groupscore(l,T.names,[G.names[j] for j in R[0][1]])[0]} (got, luck, 99th)" if l else ""),flush=True)
