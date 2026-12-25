"""Trained next-door embeddings: hidden Latin book onto a big mixed Latin map. Rule: FUZZY_PROTOCOL.md"""
from wikiemb import *
def nextdoor(a):
    """skipgram, window 1, own wrong-answer table for 'before' and 'after'"""
    s,ep,seed,mn=a; d=25; r=np.random.default_rng(seed); c=collections.Counter(w for _,x in s for w in x); V=[w for w,n in c.most_common() if n>=mn]; ix={w:i for i,w in enumerate(V)}; n=len(V); A=r.uniform(-1/d,1/d,(n,d)); O=np.zeros((2*n,d)); f=np.array([c[w] for w in V],float)**.5; cu=np.cumsum(f); cu/=cu[-1]
    pr=[]
    for _,x in s:
        y=np.array([ix.get(w,-1) for w in x]); a_,b_=y[:-1],y[1:]; ok=(a_>=0)&(b_>=0); a_,b_=a_[ok],b_[ok]; pr.append(np.c_[np.r_[b_,a_],np.r_[a_,b_+n]])
    pr=np.concatenate(pr); N=len(pr)*ep; k=0; B=64
    for e in range(ep):
        q=pr[r.permutation(len(pr))]
        for i in range(0,len(q),B):
            lr=.05*(1-k/N); b=q[i:i+B]; m=len(b); k+=m; ng=np.searchsorted(cu,r.random((m,5)))+(b[:,1]>=n)[:,None]*n; T=np.c_[b[:,1],ng]; lab=np.zeros((m,6)); lab[:,0]=1; hit=(ng==b[:,1:2]); h=A[b[:,0]]; o=O[T]; g=lr*(lab-1/(1+np.exp(-np.einsum("mkd,md->mk",o,h)))); g[:,1:][hit]=0
            np.add.at(A,b[:,0],np.einsum("mk,mkd->md",g,o)); np.add.at(O,T.ravel(),(g[:,:,None]*h[:,None]).reshape(-1,d))
    return V,A
if __name__=="__main__":
    A={"Pliny":pl(),"Celsus":P("celsus*.tess")+ISI(),"Columella":P("columella*.tess"),"Livy":P("exam/livy*.tess"),"Jerome":P("exam/jerome*.tess")}; HH=("Columella","Livy","Jerome")
    with Pool(int(sys.argv[1])) as p:
        J=[(cut(A[h],21700),5,i,5) for h in HH for i in(1,)]+[(cut(A[h],21700),20,1,5) for h in HH]+[([x for a,v in A.items() if a!=h for x in v],5,1,20) for h in HH]; R=p.map(nextdoor,J,chunksize=1)
        for k,h in enumerate(HH):
            s=J[k][0]; mix=J[6+k][0]; Gn,Y=R[6+k]; G=S(mix,160); Y=Y[[Gn.index(w) for w in G.names]]; T=S(s,100); L=linear(T,G); print(f"\nhidden {h}",flush=True)
            LL={w:set(g) for w,g in GR.LA.items()}
            for nm,(n,X) in(("5 passes",R[k]),("20 passes",R[3+k])):
                X=X[[n.index(w) for w in T.names]]; c=ceiling(X,Y,T.names,G.names); t=[]
                for w in(.35,1.,3.): Q=sorted(p.map(one,[(close(nz(X),"cosine"),close(nz(Y),"cosine"),L,w,i,20) for i in range(8)],chunksize=1),key=lambda z:-z[0]); t.append(f"w {w}: {rate(T,G,Q,lambda x,q:x==q)}")
                print(f"   hidden map {nm:10s} ceiling: {c} | no words given: {' ; '.join(t)}",flush=True)
