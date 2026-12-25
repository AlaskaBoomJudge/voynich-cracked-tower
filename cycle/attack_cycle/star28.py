"""Follow up of the 26-30 lead: tied to counting entries or to pages? Exploratory, after seeing own.txt."""
from own import *
import stars
from lib import Design,eq,lag,feats
for ed in("ZL","IT"):
    r=stars.setup(ed); k=np.array([x["k"] for x in r]); hf=np.array([x["half"] for x in r]); P=np.array([x["p"] for x in r]); S=np.array([x["s"] for x in r]); W=np.array([len(x["w"]) for x in r],float); w=W/(W+100); X0=F([x["w"] for x in r]); Ts=list(range(3,41))
    f=np.zeros(len(r))
    for x in set(P): i=np.flatnonzero(P==x); f[i]=(k[i]-k[i].min())/max(1,np.ptp(k[i]))
    side=np.array([p[-1]=="v" for p in P])*1.; base=[f,f**2,f**3,(f==0)*1.,(f==1)*1.]; v={"place removed":base,"place removed, fronts and backs apart":base+[b*side for b in base],"place removed, front/back and halves apart":[b*m for b in base for m in(side*(hf=="a"),side*(hf=="b"),(1-side)*(hf=="a"),(1-side)*(hf=="b"))]}
    for nm,c in v.items():
        C=resid(np.array(c,float).T,list(P),k,w,0); s=np.sqrt(w)[:,None]; X=resid(X0,list(P),k,w,0); X=X-C@np.linalg.lstsq(C*s,X*s,rcond=None)[0]; L=X@X.T
        for lab,ok in(("all",hf[:,None]==hf),("first half",(hf[:,None]==hf)&(hf=="a")),("second half",(hf[:,None]==hf)&(hf=="b"))):
            t=scores(L,ok,w,k,Ts); O=[]
            for _ in range(1500):
                k2=k.copy()
                for x in set(P): i=np.flatnonzero(P==x); k2[i]=k[rng.permutation(i)]
                O.append(scores(L,ok,w,k2,Ts))
            p,z=fam(t,np.array(O)); print(ed,nm,lab,"p %.3f"%p,"best",[(Ts[i//2],["smooth","same"][i%2],round(float(z[i]),1)) for i in np.argsort(-z)[:2]],"smooth z T13,27,28,29,30",[round(float(z[2*(T-3)]),1) for T in(13,27,28,29,30)],flush=True)
    # the study's own test with every length 3-40
    v=lambda q:[p[q] for p in r]; d=lag(k); nu=[eq(v("p")),eq(v("leaf")),eq(v("s"))]+[np.exp(-d/t) for t in(3,10,30)]
    D=Design(["x"]*len(r),v("half"),nu,[((T,kk),None,((d%T==0)&(d>0))*1. if kk=="same" else np.cos(2*np.pi*d/T)) for T in Ts for kk in("same","smooth")],[len(p["w"]) for p in r])
    p,z,p1=D.test([p["w"] for p in r],np.random.default_rng(99),3000); print(ed,"study's own test, T 3-40: p %.3f"%p,[(D.names[i],round(float(z[i]),1),round(float(p1[i]),3)) for i in np.argsort(-z)[:6]],"28:",[(n,round(float(z[i]),1),round(float(p1[i]),3)) for i,n in enumerate(D.names) if n[0] in(13,28,29,30)],flush=True)
