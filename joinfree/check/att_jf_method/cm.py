"""own measuring tools, written afresh"""
import os
for v in("OPENBLAS_NUM_THREADS","OMP_NUM_THREADS","MKL_NUM_THREADS"): os.environ[v]="1"
import re,collections,math,random,pickle,sys
import numpy as np
ROOT="PROJECT/"
HERE=os.path.dirname(os.path.abspath(__file__))+"/"
rd=lambda f:[x for l in open(ROOT+"recut/"+f,encoding="utf-8") if (x:=l.split())]
VF=[lambda w:next((c for c in w if c in "ktpfKTPF"),"-"),lambda w:next((c for c in w if c in "CS"),"-"),lambda w:min(3,w.count("e")),lambda w:min(3,w.count("i")),lambda w:"d" in w,lambda w:w[-1]]
RF=[lambda w:w[0],lambda w:w[-1],lambda w:min(9,len(w))//2,lambda w:min(4,sum(c in "aeiouy" for c in w)),lambda w:"s" in w,lambda w:"r" in w]
# letter-shape variables for real books, one for one like the Voynich's
BF=[lambda w:next((c for c in w if c in "bfhklſt"),"-"),lambda w:next((c for c in w if c in "cs"),"-"),lambda w:min(3,w.count("e")),lambda w:min(3,sum(w.count(c) for c in "i")),lambda w:"d" in w,lambda w:w[-1]]
def sq(w):
    for a,b in (("cth","T"),("ckh","K"),("cph","P"),("cfh","F"),("ch","C"),("sh","S")): w=w.replace(a,b)
    return w
def voy(e,h):
    """rows of tokens: word,page,physical line,piece,paragraph,place from left,right counting unreadable; plus break reason"""
    path={"ZL":"data/raw/zl/ZL3b-n.txt","IT":"replication/IT2a-n.txt"}[e]; R=[]; d={}; pc=0; li=0; pa=0; pg=None
    for l in open(ROOT+path,encoding="latin-1"):
        m=re.match(r"<(f\w+)>\s*<!(.*?)>",l)
        if m: d=dict(re.findall(r"\$(\w)=(\w)",m[2])); pa+=1; continue
        m=re.match(r"<(f\w+)\.\d+\w*,(.)P(\w)>\s+(.*)",l)
        if not m or d.get("H")!=h or (h=="1")!=(d.get("L")=="A"): continue
        x=m[4]; li+=1
        if m[2] in "@*" or "<%>" in x: pa+=1
        pc+=1; k=0; ws=[]
        for j,s in enumerate(x.split("<->")):
            if j: ws.append("|")
            s=re.sub(r"<.*?>","",s); s=re.sub(r"\[(.*?):.*?\]",r"\1",s); s=re.sub(r"@\d+;","*",s); s=re.sub(r"[{}']","",s)
            for y in re.split(r"[.,\s]+",s.strip()):
                if y: ws.append(sq(y) if re.fullmatch(r"[a-z]+",y) else None)
        n=sum(w!="|" for w in ws)
        for w in ws:
            if w=="|": pc+=1; continue
            if w is None: pc+=1
            else: R.append((w,m[1],li,pc,pa,k,n-1-k,m[3]))
            k+=1
        if "<$>" in x: pa+=1
    return R
def tolines(R):
    o=[];c=None
    for r in R:
        if r[3]!=c: o.append([]); c=r[3]
        o[-1].append(r[0])
    return o
def near_matrix(ty,k=2):
    """types x types: at most k changes apart"""
    n=len(ty); ln=np.array([len(w) for w in ty]); m=ln.max(); C=np.zeros((n,m),np.int32)
    for i,w in enumerate(ty): C[i,:len(w)]=[ord(c) for c in w]
    N=np.zeros((n,n),bool)
    by={l:np.where(ln==l)[0] for l in range(1,m+1)}
    for la in by:
        for lb in range(la,min(m,la+k)+1):
            A=by[la];B=by[lb]
            if not len(A) or not len(B): continue
            p=[np.full((len(A),len(B)),j,np.int8) for j in range(lb+1)]
            for i in range(la):
                q=[np.full((len(A),len(B)),i+1,np.int8)]
                for j in range(lb):
                    ne=(C[A,i][:,None]!=C[B,j][None]).astype(np.int8); q.append(np.minimum(np.minimum(p[j+1]+1,q[-1]+1),p[j]+ne).astype(np.int8))
                p=q
            r=p[-1]<=k; N[np.ix_(A,B)]=r; N[np.ix_(B,A)]=r.T
    return N
class Tx:
    """L: list of lines (pieces). ln/pos as in process.py"""
    def __init__(s,L,F="V",near=True):
        F={"V":VF,"R":RF,"B":BF}[F]
        s.L=L; s.W=[w for x in L for w in x]; s.n=len(s.W); s.ln=np.array([i for i,x in enumerate(L) for _ in x]); s.col=np.array([j for x in L for j in range(len(x))]); s.ll=np.array([len(x) for x in L for _ in x])
        s.pos=np.where(s.col==0,0,np.where(s.col==s.ll-1,2,1)); s.ty,s.t=np.unique(s.W,return_inverse=True)
        s.F=np.stack([np.unique([str(f(w)) for w in s.ty],return_inverse=True)[1] for f in F]).astype(np.int16); s.N=near_matrix(list(s.ty)) if near else None
        s.g=(np.arange(s.n)//250)*3+s.pos
    def strata(s,mode):
        i=np.arange(s.n)
        if mode=="line": return s.ln*3+s.pos
        if mode=="exact": return (i//250)*16+np.minimum(s.col,3)*4+np.minimum(s.ll-1-s.col,3)
        return (i//int(mode))*3+s.pos
    def shuf(s,r,g): o0=np.argsort(g,kind="stable"); q=np.lexsort((r.random(s.n),g)); t=s.t.copy(); t[o0]=s.t[q]; return t
def pairstats(T,t,a,b,nonear=0):
    """means over pairs: likeness, variance of count, covariance part, per variable, far-likeness, share near"""
    x=T.F[:,t[a]]==T.F[:,t[b]]; nr=T.N[t[a],t[b]] if T.N is not None else np.zeros(len(a),bool)
    c=x.sum(0); o={"m":x.mean(),"v":c.var(),"cov":c.var()-(x.mean(1)*(1-x.mean(1))).sum(),"near":nr.mean(),"same":(t[a]==t[b]).mean()}
    for i in range(6): o[f"f{i}"]=x[i].mean()
    k=~nr; y=x[:,k]; c2=c[k]; o["m_far2"]=y.mean(); o["v_far2"]=c2.var(); o["cov_far2"]=c2.var()-(y.mean(1)*(1-y.mean(1))).sum()
    k=t[a]!=t[b]; y=x[:,k]; o["m_diff"]=y.mean(); o["v_diff"]=c[k].var()
    z=[(x[i][(~nr)&((c-x[i])<=2)]).mean() for i in range(6)]; o["far"]=np.mean(z)
    return o
def excess(T,P,mode="250",R=40,seed=5,stats=pairstats):
    """P: name->(a,b). returns name->stat->(excess*100,z)"""
    r=np.random.default_rng(seed); g=T.strata(mode) if isinstance(mode,str) else mode; f=lambda t:{(n,k):v for n,(a,b) in P.items() for k,v in stats(T,t,a,b).items()}
    t=f(T.t); Z=[f(T.shuf(r,g)) for _ in range(R)]; o={}
    for k in t: v=np.array([z[k] for z in Z]); o[k]=(100*(t[k]-v.mean()),(t[k]-v.mean())/max(v.std(),1e-12))
    return o
def inline(T,ks,mask=None):
    P={}; I=np.arange(T.n)
    for k in ks:
        a=I[:-k][T.ln[:-k]==T.ln[k:]]
        if mask is not None: a=a[mask[a]&mask[a+k]]
        P[k]=(a,a+k)
    return P
def bundle(o,ks=(1,2,3),v="v",m="m"): return np.mean([o[k,v][0] for k in ks])/np.mean([o[k,m][0] for k in ks])
