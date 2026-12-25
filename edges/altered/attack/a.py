"""Attack: own marking code, own scorer; redraw the random fondness many times; original word order vs shuffled."""
import sys,glob,re,os
A=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,os.path.dirname(A))
import numpy as np, lib
from collections import Counter
R=lib.ROOT; D=lib.load("ZL","23"); w0=D["w"]; N=len(w0); ok=np.array([x!="" for x in w0]); n=ok.sum()
con=np.zeros(N,bool); con[1:]=(D["brk"][1:]==0)&(D["i"][1:]>0)&ok[1:]&ok[:-1]
V=set("aeiouyáéíóúàèìòùäöüœæv")
page=np.unique(D["page"].astype(str),return_inverse=True)[1]; sh=np.unique(D["sheet"].astype(str),return_inverse=True)[1]
def books():
    out=[]; short=[]
    for f in sorted(glob.glob(R+"/data/raw/medieval_books/*.txt")+glob.glob(R+"/data/raw/latin_verse/*.txt")+glob.glob(R+"/recut/texts/*_clean.txt")+[x for x in glob.glob(R+"/recut/texts3/*.txt") if "seam" not in x]):
        W=re.findall(r"[^\W\d_]+",open(f,encoding="utf8",errors="replace").read().lower()); nm=os.path.basename(f)[:-4]
        (out if len(W)>=n else short).append((nm,np.array(W[:n],object),len(W)))
    return out,short
def dem(cols,*Y,it=25):
    Y=[y.astype(float).copy() for y in Y]; cs=[np.unique(np.asarray(c).astype(str),return_inverse=True)[1] for c in cols]
    for _ in range(it):
        for c in cs:
            k=np.bincount(c)
            for y in Y: y-=(np.bincount(c,y)/k)[c]
    return Y
def case(seq,S,rng,sd=1.2):
    ty=sorted(set(seq)); a=dict(zip(ty,rng.normal(0,sd,len(ty)))); w=np.full(N,"",object); w[ok]=seq
    v=np.array([(x[-1:] in V) and x!="" for x in w]); p=np.zeros(N); p[con]=np.where(v[:-1][con[1:]],.9,-.9); p[~con]=-.3
    inS=np.array([x[:1] in S and x!="" for x in w]); al=np.array([a.get(x,0) for x in w]); q=inS&(rng.random(N)<1/(1+np.exp(-(al+p))))
    Ea=np.full(N,"",object); Ea[con]=np.where(v[:-1][con[1:]],"y","l"); nx=np.zeros(N,bool); nx[:-1]=con[1:]
    En=np.full(N,"",object); vv=np.zeros(N,bool); vv[:-1]=v[1:]; En[nx]=np.where(vv[nx],"y","l")
    ix=np.where(inS&((Ea!="")|(En!="")))[0]
    C=[D["page"][ix],np.minimum(D["i"][ix],5),np.minimum(D["n"][ix]-1-D["i"][ix],2),D["top"][ix],[x[-1] for x in w[ix]],[min(max(len(x),2),6) for x in w[ix]]]
    return dict(op=np.array([str(int(x)) for x in q[ix]],object),B=w[ix],g=np.full(len(ix),"o"),E=Ea[ix],En=En[ix],sh=D["sheet"][ix],C=[np.asarray(c).astype(str) for c in C]),al[ix]
def mine(P,al):
    """own scorer. fondness: other-half sheets, mean of q-rate after y and l, shrunk; alternating demeaning; near minus far. Also with the TRUE fondness."""
    q=(P["op"]=="1").astype(float); b=np.unique(P["B"].astype(str),return_inverse=True)[1]; s=np.unique(P["sh"].astype(str),return_inverse=True)[1]; K=b.max()+1; f=np.zeros(len(q))
    for t in range(s.max()+1):
        r=0
        for e in("y","l"):
            m=(s!=t)&(P["E"]==e); r=r+.5*(np.bincount(b[m],q[m],K)+3*q[m].mean())/(np.bincount(b[m],minlength=K)+3)
        f[s==t]=r[b[s==t]]
    o=[]
    for E in(P["E"],P["En"]):
        m=E!=""; y=(E[m]=="y").astype(float); c=[x[m] for x in P["C"]]; Y,Q,F,T=dem(c,y,q[m],f[m],1/(1+np.exp(-al[m]))); o+=[(Y*F).sum()/(Q*F).sum(),(Y*T).sum()/(Q*T).sum()]
        if len(o)==2: e2,q2=dem(c+[b[m]],y,q[m]); bw=(e2*q2).sum()/(q2*q2).sum()
    return (o[0]-o[2])/bw,(o[1]-o[3])/bw,o[0]/bw
def letters(W):
    c=Counter(x[0] for x in W); S=set(); t=0
    for k,v in c.most_common():
        if t<.33*len(W): S.add(k); t+=v
    return S
if __name__=="__main__":
    B,short=books(); print("words needed",n,"used",len(B),"too short:",[(x[0],x[2]) for x in short])
    G=[set(zip(W[:-4],W[1:-3],W[2:-2],W[3:-1],W[4:])) for _,W,_ in B]
    for i in range(len(B)):
        for j in range(i):
            z=len(G[i]&G[j])/min(len(G[i]),len(G[j]))
            if z>.02: print("overlap %.2f"%z,B[i][0],B[j][0])
    K=int(sys.argv[1]); res=np.zeros((len(B),2,K,5))
    for i,(nm,W,_) in enumerate(B):
        S=letters(W); W2=W.copy(); r=np.random.default_rng(5); pg=page[ok]
        for p in np.unique(pg): I=np.where(pg==p)[0]; W2[I]=W[I][r.permutation(len(I))]
        for o,seq in enumerate((W,W2)):
            for k in range(K):
                P,al=case(seq,S,np.random.default_rng(1000*k+7)); s=lib.score(P,1,0); res[i,o,k]=[s["L"],s["near"],*mine(P,al)]
        c=Counter(x for x in W if x[0] in S); eff=sum(c.values())**2/sum(v*v for v in c.values())
        a=res[i]; print(f"{nm[:42]:42s} eff.bodies {eff:5.0f} | true order L mean {a[0,:,0].mean():+.2f} sd {a[0,:,0].std():.2f} wrong {(a[0,:,0]>.5).mean():.2f} own {a[0,:,2].mean():+.2f} sd {a[0,:,2].std():.2f} r {np.corrcoef(a[0,:,0],a[0,:,2])[0,1]:.2f} | shuffled sd {a[1,:,0].std():.2f} wrong {(a[1,:,0]>.5).mean():.2f}",flush=True)
    for o,t in enumerate(("true order","shuffled")):
        for j,l in enumerate(("L theirs","near theirs","L own","L own, true fondness","near own")):
            x=res[:,o,:,j]; h=(x>.5).sum(0); print(f"{t:10s} {l:22s} median {np.median(x):+.2f} 5-95% {np.percentile(x,5):+.2f} {np.percentile(x,95):+.2f} wrong {(x>.5).mean():.3f} | books wrong of {len(B)} per redraw {sorted(h.tolist())} pass(<=10%) {(h<=.1*len(B)).mean():.2f}")
    np.save(A+"/res.npy",res)
