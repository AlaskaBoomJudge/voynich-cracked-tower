"""analyze.py: all measures for planted twins, real pairs and the Voynich pairs. Averages over copies."""
import sys,json,glob,re,numpy as np
from scipy.stats import rankdata
M=["cos","own","next","swap","hitL","hitB","shareL","shareB"]; SIGN=dict(cos=1,own=-1,next=-1,swap=-1,hitL=-1,hitB=-1,shareL=-1,shareB=-1)
def auc(a,b): r=rankdata(np.r_[a,b]); return (r[:len(a)].sum()-len(a)*(len(a)+1)/2)/(len(a)*len(b)) if len(a) and len(b) else np.nan
def share(a,b,na,nb):   # log2 odds for the true one at a-places and b-places
    q=na/(na+nb); H=-(q*np.log2(q)+(1-q)*np.log2(1-q)); return 1-(q*np.logaddexp2(0,-a).mean()+(1-q)*np.logaddexp2(0,-b).mean())/H
def one(f):
    z=np.load(f); z={k:z[k] for k in z.files}; L=[str(x) for x in z["L"]]; n=len(L); e=z["emb"]; e=e-e.mean(0); e/=np.linalg.norm(e,axis=1,keepdims=True); al,si=z["al"],z["si"]; I=[np.flatnonzero(al==i) for i in range(n)]; J=[np.flatnonzero(si==i) for i in range(n)]; out={k:np.full((n,n),np.nan) for k in M+["c_"+m for m in M]}
    LF,CF,CN,SF,SN=(z[k] for k in("LF","CF","CN","SF","SN")); cv=cc(json.load(open("twins/ai/%s.json"%TX)),L)
    for i in range(n):
        for j in range(i):
            if min(len(I[i]),len(I[j]))<5 or min(len(J[i]),len(J[j]))<5: continue
            a,b=I[i],I[j]; s,t=J[i],J[j]; na,nb=len(a),len(b)
            d1,d2=LF[a,i]-LF[a,j],LF[b,j]-LF[b,i]; n1,n2=SN[s,i]-SN[s,j],SN[t,j]-SN[t,i]; g1,g2=SF[s,i]-SF[s,j],SF[t,j]-SF[t,i]
            v=dict(cos=e[i]@e[j],own=(d1.mean()+d2.mean())/2,next=(n1.mean()+n2.mean())/2,hitL=auc(d1,-d2),hitB=auc(g1+n1,-(g2+n2)),shareL=share(d1,d2,na,nb),shareB=share(g1+n1,g2+n2,na,nb)); v["swap"]=v["own"]+v["next"]
            d1,d2=CF[a,i]-CF[a,j],CF[b,j]-CF[b,i]; n1,n2=CN[a,i]-CN[a,j],CN[b,j]-CN[b,i]
            w=dict(cos=cv[i,j],own=(d1.mean()+d2.mean())/2,next=(n1.mean()+n2.mean())/2,hitL=auc(d1,-d2),hitB=auc(d1+n1,-(d2+n2)),shareL=share(d1,d2,na,nb),shareB=share(d1+n1,d2+n2,na,nb)); w["swap"]=w["own"]+w["next"]
            for m in M: out[m][i,j]=out[m][j,i]=v[m]; out["c_"+m][i,j]=out["c_"+m][j,i]=w[m]
    return L,out,z
def cc(j,L):   # neighbor-count likeness, as in tinyai/maps.py
    from collections import Counter,defaultdict
    l=defaultdict(Counter); r=defaultdict(Counter)
    for _,P in j["PG"]:
        for ws,_,_ in P:
            for w in ws:
                q=["^"]+list(w)+["$"]
                for a,b in zip(q,q[1:]): r[a][b]+=1; l[b][a]+=1
    K=L+["^","$"]; X=[]
    for c in L:
        u=np.array([l[c][k] for k in K],float); v=np.array([r[c][k] for k in K],float); X.append(np.r_[np.sqrt(u/u.sum()),np.sqrt(v/max(v.sum(),1))])
    X=np.array(X); X-=X.mean(0); X/=np.linalg.norm(X,axis=1,keepdims=True); return X@X.T
def costume(z,L,p,par):   # first lines only: new shape p against its parents together; hit rate, before / before+after; AI and counts
    i=L.index(p); q=[L.index(c) for c in par]; al,top,si,st=z["al"],z["top"],z["si"],z["st"]; LS=lambda x:np.logaddexp2.reduce(x,axis=1)
    A=(al==i)&top; B=np.isin(al,q)&top; a=(si==i)&st; b=np.isin(si,q)&st
    if min(A.sum(),B.sum())<8 or min(a.sum(),b.sum())<5: return [np.nan]*4
    f=lambda F,N,m:(F[m,i]+N[m,i])-LS(F[m][:,q]+N[m][:,q]); g=lambda F,m:F[m,i]-LS(F[m][:,q])
    return [auc(g(z["LF"],A),g(z["LF"],B)),auc(f(z["SF"],z["SN"],a),f(z["SF"],z["SN"],b)),auc(g(z["CF"],A),g(z["CF"],B)),auc(f(z["CF"],z["CN"],A),f(z["CF"],z["CN"],B))]
VP=[("C","S"),("t","k"),("p","f"),("T","K"),("m","g"),("l","r"),("p","t"),("p","k"),("f","t"),("f","k")]
