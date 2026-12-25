import sys,pickle;sys.path.insert(0,"subject/skeleton")
from base import *
from scipy.stats import spearmanr
def fit(X,y,lam=3.):
    mu,sd=X.mean(0),X.std(0)+1e-9;Z=np.c_[(X-mu)/sd,np.ones(len(X))];b=np.zeros(Z.shape[1]);R=np.eye(len(b))*lam;R[-1,-1]=0
    for _ in range(30):
        p=1/(1+np.exp(-np.clip(Z@b,-30,30)));b-=np.linalg.solve((Z*(p*(1-p))[:,None]).T@Z+R,Z.T@(p-y)+R@b)
    return mu,sd,b
def pred(m,X): mu,sd,b=m; return 1/(1+np.exp(-np.clip(np.c_[(X-mu)/sd,np.ones(len(X))]@b,-30,30)))
SETS={"all":range(10),"all+length":range(11),"no freq":range(9),"freq only":[9],"spread only":[0,1],"blanks only":[5,6]}
def train(R,cols,N=50,notlang=None): 
    T=[d for (n,l,s,NN,k,d) in R if k=="real" and NN==N and l!=notlang]
    return fit(np.vstack([d["X"][:,cols] for d in T]),np.concatenate([d["y"] for d in T]).astype(float))
def fixed(X): # directions said beforehand: even, few repeats, regular gaps, before blanks more than after, varied neighbours after
    Z=(X-X.mean(0))/(X.std(0)+1e-9); return -Z[:,0]-Z[:,1]-Z[:,2]-Z[:,3]-Z[:,4]+Z[:,5]
def tstats(d,p=None):
    X=d["X"];o={}
    if p is not None: o["count"]=(p>.8).sum(); o["glue"]=((p>.8)&(np.maximum(d["zn2"],-d["zp2"])>3)).sum()
    for e in(1,2): o[f"linkN{e}"]=np.mean(d[f"zn{e}"]**2);o[f"linkP{e}"]=np.mean(d[f"zp{e}"]**2)
    o["sdclump"]=X[:,0].std();o["sdnb"]=X[:,5].std();o["sdpb"]=X[:,6].std();o["cover"]=d["cover"];o["free2"]=d["free2"]
    return o
