import sys,os; H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,os.path.join(H,"..","fillers"))
from fill import *
f=lambda x:x*np.log(np.maximum(x,1e-12))
def table2(t,sel,lab,K):
    a,b=lab[t.w[:-1]],lab[t.w[1:]]; ok=(t.piece[:-1]==t.piece[1:])&sel[:-1]; M=np.zeros((K+1,K+1)); np.add.at(M,(a[ok],b[ok]),1); return M
def loss(M,K):
    """information lost per use of the rarer word when i and j are merged"""
    D=np.zeros((K,K))
    for X in(M[:K],M[:,:K].T):
        F=f(X).sum(1); r=X.sum(1)
        for i in range(K): D[i]+=F[i]+F-f(X[i]+X).sum(1)-(f(r[i])+f(r)-f(r[i]+r))
    n=np.minimum.outer(M[:K].sum(1)+M[:,:K].sum(0),M[:K].sum(1)+M[:,:K].sum(0)); return np.where(n>0,D/np.maximum(n,1),9)
def cluster(t,sel,K=300,stops=(225,150,100,60)):
    c=np.bincount(t.w[sel],minlength=len(t.types)); top=np.argsort(-c)[:K]; K=len(top); lab=np.full(len(t.types),K); lab[top]=np.arange(K); g=np.arange(K); out={}; M=table2(t,sel,lab,K); live=np.ones(K,bool); n=K
    while n>min(stops):
        D=loss(M,K); D[~live]=9; D[:,~live]=9; D[np.tril_indices(K)]=9; o=np.argsort(D,axis=None)[:400]; used=set(); k=0
        for q in o:
            i,j=divmod(int(q),K)
            if i in used or j in used or D[i,j]>=9: continue
            M[i]+=M[j]; M[j]=0; M[:,i]+=M[:,j]; M[:,j]=0; live[j]=False; g[g==j]=i; used|={i,j}; n-=1; k+=1
            if n in stops: out[n]=g.copy()
            if k>=8 or n<=min(stops): break
        if not k: break
    return top,out
def run(t,rng,true=None):
    half=t.line//20%2; A,B=half==0,half==1; top,out=cluster(t,A); o=lambda w,n=8:order(w[B],t.piece[B],t.line[B],rng,n); b0=o(t.w,16); r=[]
    for s,g in sorted(out.items(),reverse=True):
        def lab(g): l=np.arange(len(t.types)); l[top]=top[g]; return l[t.w]
        v=o(lab(g)); bins=np.arange(len(top))//25; z=[]
        for _ in range(8): p=permbin(bins,rng); gg=g[p]; m={}; z.append(o(lab(np.array([m.setdefault(x,i) for i,x in enumerate(gg)])),4))
        x=dict(classes=s,after=round(float(v),3),chance=round(float(np.mean(z)),3),rise=round(float(v-np.mean(z)),3))
        if true is not None:
            same=np.equal.outer(g,g); T_=np.equal.outer(true[top],true[top])&(true[top]>=0)[:,None]; np.fill_diagonal(same,0); np.fill_diagonal(T_,0); x["true pairs found"]=round(float((same&T_).sum()/max(1,T_.sum())),2); x["merged pairs true"]=round(float((same&T_).sum()/max(1,same.sum())),2)
        r.append(x)
    return b0,r
