from embmatch import emb
from voyvote import *
from scipy.optimize import linear_sum_assignment as LSA
def nz(X): X=X-X.mean(0); return X/np.linalg.norm(X,axis=1,keepdims=True)
def wp(a):
    X,Y,seed,n0=a; r=np.random.default_rng(seed); best=(-9,None); d=X.shape[1]
    for _ in range(n0):
        Q=np.linalg.qr(r.normal(size=(d,d)))[0]; old_=-9
        for it in range(60):
            i,j=LSA(-(X@Q@Y.T)); u,_1,v=np.linalg.svd(X.T@Y[j]); Q=u@v; f=float(((X@Q)*Y[j]).sum(1).mean())
            if f<old_+1e-6: break
            old_=f
        if f>best[0]: best=(f,j)
    return best
def blob(X,r): w,v=np.linalg.eigh(np.cov(X.T)); return nz(r.normal(size=X.shape)*np.sqrt(np.maximum(w,0))@v.T)
if __name__=="__main__":
    N=20000; C=lambda b:cut(b,N); GL2=["Latin","Italian","German","English","Hungarian","Finnish","Turkish","Korean"]
    T={"Columella (Latin farming)":C(P("columella*.tess")),"Livy (Latin history)":C(P("exam/livy*part.1*.tess")),**{l+" gospels":gospel(l,N) for l in("Latin","Italian","Spanish","German","English","Hungarian","Turkish","Korean")},"Columella, 2 spellings":split(C(P("columella*.tess")),300,2),"Voynich ZL 23":cut(vtext("ZL","23"),N),"Voynich IT 23":cut(vtext("IT","23"),N),"Voynich ZL scribe 1":vtext("ZL","1"),**{f"seam book {i}":cut(vtext("ZL","23",i),N) for i in(1,2,3)},"self-copying 1":made("data__controls__selfcitation__selfcite_seed1.txt",N),"self-copying 2":made("data__controls__selfcitation__selfcite_seed2.txt",N),"Naibbe cipher":made("data__controls__naibbe__greshko_nathist_output_ciphertext.txt",N),"Columella, words shuffled":shuf(C(P("columella*.tess"))),"Voynich, words shuffled":shuf(cut(vtext("ZL","23"),N))}
    G={g:emb(C(old(g)),120,20) for g in GL2}; r=np.random.default_rng(1); jobs=[]; lab=[]; EX={}
    for k,s in T.items():
        t,X=emb(s,120,20); EX[k]=(t.names,nz(X))
        for g in GL2:
            if g in k and "gospels" in k and g!="Latin": continue
            Y=nz(G[g][1]); jobs.append((EX[k][1],Y,1,40)); lab.append((k,g,0))
            for b in range(4): jobs.append((blob(EX[k][1],r),Y,2+b,40)); lab.append((k,g,1))
    with Pool(int(sys.argv[1])) as p: out=p.map(wp,jobs,chunksize=4)
    print("text | fit | blob's fit | fit minus blob, mean over guides (lowest, highest) | by guide")
    for k in T:
        d={}; f0=[];b0=[]; ex=""
        for g in GL2:
            a=[o[0] for o,l in zip(out,lab) if l==(k,g,0)]; b=[o[0] for o,l in zip(out,lab) if l==(k,g,1)]
            if a: d[g]=a[0]-np.mean(b); f0.append(a[0]); b0.append(np.mean(b))
            if a and g=="Latin" and "Latin" in k: j=[o[1] for o,l in zip(out,lab) if l==(k,g,0)][0]; q=G[g][0].names; ex=f" | right words {sum(x==q[y] for x,y in zip(EX[k][0],j))} of {len(set(EX[k][0])&set(q))}"
        v=list(d.values()); print(f"{k:28s} {np.mean(f0):.3f} | {np.mean(b0):.3f} | {np.mean(v):+.3f} ({min(v):+.3f}, {max(v):+.3f}) | "+" ".join(f"{g[:3]} {x:+.3f}" for g,x in d.items())+ex,flush=True)
