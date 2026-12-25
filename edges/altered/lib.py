import re,os,collections
import numpy as np
import scipy.sparse as sp
from scipy.linalg import cho_factor,cho_solve
H=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.join(H,"..","..")
F={"ZL":ROOT+"/data/raw/zl/ZL3b-n.txt","IT":ROOT+"/replication/IT2a-n.txt"}
def load(rd,hands,comma=True):
    """list of tokens as dict arrays; w='' marks unreadable"""
    page=sheet=h=None; T=[]; ln=0
    for l in open(F[rd],encoding="utf8",errors="replace"):
        l=l.rstrip("\n")
        if m:=re.match(r"<(f\w+)>\s*<!(.*)>",l):
            page=m[1]; g=lambda k:(re.search(r"\$%s=(\S)"%k,m[2]) or [0,"?"])[1]
            h=g("H"); sheet=g("Q")+g("B"); continue
        m=re.match(r"<f\w+\.\w+,(.)P(.)>\s*(.*)",l)
        if not m or h not in hands: continue
        s=m[3]; top="<%>" in s; s=re.sub(r"\[([^:\]]*):[^\]]*\]",r"\1",s); s=s.replace("<->","|"); s=re.sub(r"<[^>]*>|[{}']","",s)
        s=re.sub(r"\s","",s); ln+=1; L=[]; brk=1; sep=1
        for x in re.split(r"([.,|])",s):
            if x in(".",",","|"):
                if x=="|": brk=1
                if x==",": sep=0
                continue
            if not x: continue
            x=x.replace("ch","C").replace("sh","S")
            if re.search(r"[^a-zA-Z]",x): x=""
            if x=="" : pass
            L.append([x,brk,0 if sep else 1]); brk=0; sep=1
        n=len(L)
        for i,(x,b,c) in enumerate(L): T.append((x,b,c,i,n,int(top),page,sheet,ln))
    k=("w","brk","comma","i","n","top","page","sheet","line")
    D={a:np.array([t[j] for t in T],dtype=object if a in("w","page","sheet") else int) for j,a in enumerate(k)}
    return D
def ecls(w): return "" if not w else ("y" if w[-1]=="y" else "l" if w[-1] in "lnr" else "o")
def split1(w): return (1,w[1:]) if w[:1]=="q" and len(w)>1 else (0,w)
def split2(w):
    a=""; 
    if w[:1]=="q" and len(w)>1: a="q"; w=w[1:]
    if w[:1] in("o","y") and len(w)>1: a+=w[0]; w=w[1:]
    return a,w
def dummies(cols):
    M=[]
    for c in cols:
        u,ix=np.unique(np.asarray(c).astype(str),return_inverse=True); X=sp.csr_matrix((np.ones(len(ix)),(np.arange(len(ix)),ix)),shape=(len(ix),len(u))); M.append(X if not M else X[:,1:])
    return sp.hstack(M).tocsr()
def resid(X,*Y):
    X=sp.csr_matrix(X); X=X[:,np.asarray(X.sum(0)).ravel()>0]; G=(X.T@X).toarray(); G[np.diag_indices(len(G))]+=1e-6; f=cho_factor(G,overwrite_a=True); Y=np.stack(Y,1).astype(float); R=Y-X@cho_solve(f,X.T@Y); R-=X@cho_solve(f,X.T@R)
    return R.T
def build(D,rule=1,left=False,comma=True,vowel=None):
    w=D["w"]; N=len(w); con=(D["brk"][1:]==0)&(D["i"][1:]>0)
    if not comma: con&=D["comma"][1:]==0
    prev=np.full(N,"",object); prev[1:][con]=w[:-1][con]; nxt=np.full(N,"",object); nxt[:-1][con]=w[1:][con]
    ec=vowel or ecls; E=np.array([ecls(x) if not vowel else vowel(x) for x in prev]); En=np.array([ec(x) for x in nxt])
    cut=split1 if rule==1 else split2; O=[cut(x) if x else ("","") for x in w]
    op=np.array([str(a) for a,b in O],object); B=np.array([b for a,b in O],object)
    ok=np.array([bool(x) for x in w])
    if rule==1: ok&=np.array([b[:1]=="o" for b in B])
    use=ok&((np.isin(E,["y","l"]))|(np.isin(En,["y","l"])))
    ix=np.where(use)[0]; g=np.array([b[0] for b in B[ix]])
    C=[D["page"][ix],np.minimum(D["i"][ix],5),np.minimum(D["n"][ix]-1-D["i"][ix],2),D["top"][ix],[b[-1] for b in B[ix]],[min(max(len(b),2),6) for b in B[ix]]]
    if rule==2: C.append(g)
    if left: C+= [[p[:1] or "-" for p in prev[ix]],[min(len(p),6) for p in prev[ix]]]
    return dict(op=op[ix],B=B[ix],g=g,E=E[ix],En=En[ix],sh=D["sheet"][ix],C=[np.asarray(c).astype(str) for c in C],ix=ix)
def fond(P,rule,a=3.):
    """per case: q (or opening value z) and the body's fondness, from other sheets"""
    n=len(P["B"]); use=np.isin(P["E"],["y","l"]); y=(P["E"]=="y").astype(int)
    z=np.zeros(n); f=np.zeros(n); ub,bi=np.unique(P["B"].astype(str),return_inverse=True); uo,oi=np.unique(P["op"].astype(str),return_inverse=True); ug,gi=np.unique(P["g"],return_inverse=True)
    gb=np.zeros(len(ub),int); gb[bi]=gi
    us,si=np.unique(P["sh"].astype(str),return_inverse=True)
    A=np.zeros((len(us),len(ub),len(uo),2)); np.add.at(A,(si[use],bi[use],oi[use],y[use]),1); T=A.sum(0)
    for s in range(len(us)):
        N=T-A[s]                                   # body x opening x E
        G=np.zeros((len(ug),len(uo),2)); np.add.at(G,gb,N)
        mu=(G+.5)/(G+.5).sum(1,keepdims=True)      # P(op|g,E)
        r=(N+a*mu[gb])/(N.sum(1,keepdims=True)+a); r=r.mean(2)  # E-standardised
        if rule==1: v=np.broadcast_to((uo=="1").astype(float),(len(ug),len(uo)))
        else:
            pg=(G[:,:,1].sum(1)+1)/(G.sum((1,2))+2); v=(G[:,:,1]+5*pg[:,None])/(G.sum(2)+5)-pg[:,None]
        m=si==s; f[m]=(r*v[gb]).sum(1)[bi[m]]; z[m]=v[gi[m],oi[m]]
    return z,f,bi
def score(P,rule=1,boot=0,seed=0):
    z,f,bi=fond(P,rule); us,si=np.unique(P["sh"].astype(str),return_inverse=True); S=np.zeros((len(us),6)); out={}
    for k,(nm,E) in enumerate((("near",P["E"]),("far",P["En"]))):
        m=np.isin(E,["y","l"]); y=(E[m]=="y").astype(float); X=dummies([c[m] for c in P["C"]])
        ry,rz,rf=resid(X,y,z[m],f[m]); np.add.at(S[:,2*k],si[m],ry*rf); np.add.at(S[:,2*k+1],si[m],rz*rf)
        if k==0:
            out["n"]=int(m.sum()); out["sdf"]=float(f[m].std())
            c=np.bincount(bi[m],minlength=bi.max()+1); keep=c[bi[m]]>1; b=bi[m][keep]
            XB=dummies([b]+[c0[m][keep] for c0 in P["C"]]); ey,ez=resid(XB,y[keep],z[m][keep]); np.add.at(S[:,4],si[m][keep],ey*ez); np.add.at(S[:,5],si[m][keep],ez*ez)
            # body beyond nothing / beyond q : held-out body means
            for lab,XX in(("body",X),("body|q",sp.hstack([X,sp.csr_matrix(z[m][:,None])]))):
                r=resid(XX,y)[0]; sb=np.zeros((len(us),bi.max()+1)); nb=sb.copy(); np.add.at(sb,(si[m],bi[m]),r); np.add.at(nb,(si[m],bi[m]),1)
                e=((sb.sum(0)-sb)/(nb.sum(0)-nb+5))[si[m],bi[m]]; t=np.bincount(si[m],r*e,minlength=len(us)); out[lab]=float(t.sum()/np.sqrt((t**2).sum()))
    def L(S):
        s=S.sum(-2); bw=s[...,4]/s[...,5]; a=s[...,0]/s[...,1]/bw; b=s[...,2]/s[...,3]/bw; return a-b,a,b,bw
    out["L"],out["near"],out["far"],out["bw"]=map(float,L(S))
    if boot:
        r=np.random.default_rng(seed); I=r.integers(0,len(us),(boot,len(us))); q=L(S[I]); out["ci"]=np.percentile(q[0],[5,95]).round(2).tolist(); out["cin"]=np.percentile(q[1],[5,95]).round(2).tolist(); out["below.5"]=float((q[0]<.5).mean())
    out["sheets"]=len(us); return out
