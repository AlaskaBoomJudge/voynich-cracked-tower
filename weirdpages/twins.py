import json; from core import *
def mats(B):
    N=len(B.P); G=np.array(B.G); out=[]
    for k in("spell","words"):
        X=np.array([B.X[k][B.pg==i].sum(0) for i in range(N)]); R=np.zeros_like(X)
        if k=="words": X=X[:,:-1]; R=R[:,:-1]     # leave out the box of rare words
        for i in range(N):
            m=GMEM(B.G[i],B.G); m[i]=False; p=X[m].sum(0)+.5*X.sum(0)/X.sum(); mu=p/p.sum()*X[i].sum(); R[i]=(X[i]-mu)/np.sqrt(mu+.5)
        R=np.clip(R,-6,6); R/=np.linalg.norm(R,axis=1,keepdims=True)+1e-9; out.append(R@R.T)
    S=np.zeros((N,N)); W={}
    for w,p in B.pw.items():
        if len(p)==2: a,b=sorted(p); S[a,b]+=1; S[b,a]+=1; W.setdefault((a,b),[]).append(w)
    r=S.sum(1); mu=np.outer(r,r)/max(r.sum(),1); return out[0],out[1],(S-mu)/np.sqrt(mu+1),S,mu,W
def pairs(B):
    a,b,c,S,mu,W=mats(B); N=len(B.P); q=[meta[n]["Q"] for n in B.names]; I,J=np.triu_indices(N,20); k=np.array([q[i]!=q[j] for i,j in zip(I,J)]); I,J=I[k],J[k]; z=lambda x:(x-x.mean())/x.std(); s=z((z(a[I,J])+z(b[I,J])))+.7*np.clip(z(c[I,J]),-2,6); return I,J,s,a,b,S,mu,W
if __name__=="__main__":
    P,_=load("ZL"); rng=np.random.default_rng(4); mx=[]; hit={f:[] for f in(.15,.3,.5)}
    for t in range(20):
        D=drift(P,rng); I,J,s,*_=pairs(Book(D)); mx.append(s.max())
    print("highest pair in 20 drift books",np.round(sorted(mx),2)); cut=max(mx)
    size=[sum(len(l[0]) for l in x) for _,x in P]
    for f in hit:
        for t in range(24):
            D=drift(P,rng); 
            while 1:
                i,j=sorted(rng.choice(len(P),2,replace=False))
                if j-i>=20 and min(size[i],size[j])>=80 and meta[P[i][0]]["Q"]!=meta[P[j][0]]["Q"]: break
            src=[w for l in D[i][1] for w in l[0]]; D[j]=(D[j][0],[([src[rng.integers(len(src))] if rng.random()<f else w for w in l[0]],l[1],l[2]) for l in D[j][1]])
            I,J,s,*_=pairs(Book(D)); v=s[(I==i)&(J==j)][0]; hit[f].append((v>cut,(s>v).sum()<5))
        print("planted twin",f,"above cut / in top five",np.mean(hit[f],0).round(2),flush=True)
    B=Book(P); I,J,s,a,b,S,mu,W=pairs(B); P2,_=load("IT"); B2=Book(P2); i2={n:i for i,n in enumerate(B2.names)}; I2,J2,s2,*_=pairs(B2); rk2={(B2.names[x],B2.names[y]):r+1 for r,(x,y) in enumerate(zip(I2[np.argsort(-s2)],J2[np.argsort(-s2)]))}; sc2={(B2.names[x],B2.names[y]):v for x,y,v in zip(I2,J2,s2)}
    un=lambda w:w.replace("T","cth").replace("K","ckh").replace("P","cph").replace("F","cfh").replace("C","ch").replace("S","sh")
    print("pairs",len(s),"above cut",(s>cut).sum(),"cut",cut.round(2)); T=[]
    def why(i,j):
        o=[]
        for k in("spell","words"):
            X=B.X[k]; x=[]
            for p in(i,j):
                m=GMEM(B.G[p],B.G); m[p]=False; c=X[B.pg==p].sum(0); g=X[m[B.pg]].sum(0); x.append((c,g/g.sum()*c.sum()))
            z=[(c-e)/np.sqrt(e+.5) for c,e in x]; pr=np.minimum(z[0],z[1]); o.append("; ".join(f"{un(B.lab[k][q])} {int(x[0][0][q])} v {x[0][1][q]:.1f} | {int(x[1][0][q])} v {x[1][1][q]:.1f}" for q in np.argsort(-pr)[:7] if pr[q]>1 and B.lab[k][q]!="other"))
        return o
    n=0
    for q in np.argsort(-s)[:60]:
        i,j=I[q],J[q]; p=(B.names[i],B.names[j]); diff=B.G[i]!=B.G[j]; T.append((p[0],p[1],B.G[i],B.G[j],round(float(s[q]),2)))
        if n<24 or (diff and n<60): print(n+1,*p,B.G[i],B.G[j],"score",round(s[q],2),"cos",round(a[i,j],2),round(b[i,j],2),"only-here words",int(S[i,j]),"v",round(mu[i,j],1),[un(w) for w in W.get((i,j),[])],"IT rank",rk2.get(p),round(float(sc2.get(p,0)),2),*(why(i,j) if n<24 else ""),sep="  ")
        n+=1
    json.dump(T,open("weirdpages/twins.json","w"))
