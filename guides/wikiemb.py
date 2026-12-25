"""Ready-made Latin embeddings against a hidden Latin book of Voynich size. Rule: FUZZY_PROTOCOL.md"""
from embmatch import *
from compare import ft
from load import norm as nrm
VF=os.path.join("..","data","raw","fasttext_wiki","wiki.la.vec")
def wiki(names):
    """vectors for normalised words: the commonest Wikipedia spelling of each"""
    need=set(names); o={}
    with open(VF,encoding="utf-8",errors="replace") as f:
        next(f)
        for l in f:
            a,_1,b=l.partition(" "); q=nrm(a)
            if len(q)==1 and q[0] in need and q[0] not in o and re.fullmatch(r"\w+",a): o[q[0]]=np.array(b.split(),float)
            if len(o)==len(need): break
    return o
nz=lambda X:(lambda Y:Y/np.linalg.norm(Y,axis=1,keepdims=True))(X-X.mean(0))
def ceiling(X,Y,nx,ny,R=20):
    iy={w:i for i,w in enumerate(ny)}; pr=[(i,iy[w]) for i,w in enumerate(nx) if w in iy]; X,Y=nz(X),nz(Y); d=max(X.shape[1],Y.shape[1]); X,Y=[np.hstack([Z,np.zeros((len(Z),d-Z.shape[1]))]) for Z in(X,Y)]; r=np.random.default_rng(0); a=b=n=0
    for _ in range(R):
        q=r.permutation(len(pr)); k=len(q)*2//3; tr=[pr[i] for i in q[:k]]; te=[pr[i] for i in q[k:]]; u,_1,v=np.linalg.svd(X[[i for i,_ in tr]].T@Y[[j for _,j in tr]]); S_=X[[i for i,_ in te]]@(u@v)@Y.T
        for s,(_,j) in zip(S_,te): k_=(s>s[j]).sum(); a+=k_==0; b+=k_<10; n+=1
    return f"{len(pr)} pairs, first {100*a/n:.0f}%, in ten {100*b/n:.0f}%"
if __name__=="__main__":
    A={"Pliny":pl(),"Celsus":P("celsus*.tess")+ISI(),"Columella":P("columella*.tess"),"Livy":P("exam/livy*.tess"),"Jerome":P("exam/jerome*.tess")}
    with Pool(int(sys.argv[1])) as p:
        H={h:cut(A[h],21700) for h in("Columella","Livy","Jerome")}; F=dict(zip(H,p.map(ft,[(s,0,20,1) for s in H.values()],chunksize=1)))
        for h,s in H.items():
            mix=[x for a,v in A.items() if a!=h for x in v]; G0=S(mix,175); W=wiki(G0.names); keep=[w for w in G0.names if w in W][:160]; G=S([(a,x) for a,x in mix],175); sel=[G.names.index(w) for w in keep]
            G.names=keep; G.f=G.f[sel]; G.sp=G.sp[sel]; G.cnt=G.cnt[sel]; Yw=np.array([W[w] for w in keep]); T0,Ym=emb(mix,175,60); Ym=Ym[[T0.names.index(w) for w in keep]]
            print(f"\nhidden {h}: {len(keep)} guide words with a Wikipedia vector",flush=True); T,X25=emb(s,100,25); X60=emb(s,100,60)[1]; n,Xf=F[h]; Xf=Xf[[n.index(w) for w in T.names]]; L=linear(T,G)
            print("   closeness agrees over true pairs (r): "+" | ".join(f"{a} to {b} {np.corrcoef(*(lambda i,j,o:(close(X[i],'cosine')[o],close(Y[j],'cosine')[o]))([k for k,w in enumerate(T.names) if w in keep],[keep.index(w) for w in T.names if w in keep],~np.eye(sum(w in keep for w in T.names),dtype=bool)))[0,1]:.2f}" for a,X in(("counts25",X25),("fastText",Xf)) for b,Y in(("Wikipedia",nz(Yw)),("my big map",nz(Ym)))),flush=True)
            for b,Y in(("Wikipedia",Yw),("my big map",Ym)):
                for a,X in(("counts 25",X25),("counts 60",X60),("fastText recipe",Xf)):
                    c=ceiling(X,Y,T.names,keep); best=None
                    for w in(.35,1.):
                        R=sorted(p.map(one,[(close(nz(X),"cosine"),close(nz(Y),"cosine"),L,w,i,20) for i in range(8)],chunksize=1),key=lambda z:-z[0]); g=rate(T,G,R,lambda x,q:x==q); best=(best or [])+[f"w {w}: {g}"]
                    print(f"   {a:16s} onto {b:11s} ceiling: {c} | no words given: {' ; '.join(best)}",flush=True)
