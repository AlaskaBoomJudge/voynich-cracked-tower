"""Is the star-list 13 / 28-30 lead a turning wheel or the page layout (about 13 paragraphs a page, 27 a leaf)?"""
from own import *
import stars
for ed in("ZL","IT"):
    r=stars.setup(ed); k=np.array([x["k"] for x in r]); hf=np.array([x["half"] for x in r]); P=np.array([x["p"] for x in r]); W=np.array([len(x["w"]) for x in r],float); w=W/(W+100); X0=F([x["w"] for x in r]); ok=hf[:,None]==hf; Ts=list(range(3,41))
    f=np.zeros(len(r)); m=np.zeros(len(r))
    for x in set(P): i=np.flatnonzero(P==x); f[i]=(k[i]-k[i].min())/max(1,np.ptp(k[i])); m[i]=k[i]-k[i].min()
    ln=(W-W.mean())/W.std()
    D={"as is":[],"place on page removed (common to all pages)":[f,f**2,f**3,(f==0)*1.,(f==1)*1.],"place + paragraph length":[f,f**2,f**3,(f==0)*1.,(f==1)*1.,ln,ln**2]}
    for nm,c in D.items():
        X=resid(X0,list(P),k,w,0)
        if c:
            C=resid(np.array(c,float).T,list(P),k,w,0); s=np.sqrt(w)[:,None]; X=X-C@np.linalg.lstsq(C*s,X*s,rcond=None)[0]
        L=X@X.T; t=scores(L,ok,w,k,Ts); O=[]
        for _ in range(3000):
            k2=k.copy()
            for x in set(P): i=np.flatnonzero(P==x); k2[i]=k[rng.permutation(i)]
            O.append(scores(L,ok,w,k2,Ts))
        p,z=fam(t,np.array(O)); n=[(T,s) for T in Ts for s in("smooth","same")]; print(ed,nm,"p %.4f"%p,[(n[i],round(float(z[i]),1)) for i in np.argsort(-z)[:4]],[(T,round(float(z[2*(T-3)]),1),round(float(z[2*(T-3)+1]),1)) for T in(7,12,30)],flush=True)
    print("paragraphs a page",Counter(P))
