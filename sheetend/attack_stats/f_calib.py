"""is the likelihood method honest? plants with the real page sizes: cover of the 95% range, false alarms for leaf and sheet, same for the redealing leaf test; also under drift"""
from data import *; from c_model import *; from b_perm import prep,leaftest
import sys
r=np.random.default_rng(11); P=[p for p in load(Bg) if p["n"]>0]; mu={"plantsB":1.44,"bathing":-.15,"stars":.55}
sh=np.array([0,.1,.2,.35,.5,.65,.8,.9,1]); tt=np.array([.6,.8,1.,1.2,1.45,1.8]); uu=np.array([0,.25,.5,.75,1.]); NS=int(sys.argv[1])
def plant(share,u,dr=0,tot=1.,line=.5):
    o=[]; v=tot**2; a={};b={}
    if dr:
        F=np.arange(26,117); d=np.linalg.cholesky(np.exp(-np.abs(F[:,None]-F)/dr)+1e-9*np.eye(len(F)))@r.normal(size=len(F))
    for p in P:
        x=a.setdefault((p["g"],p["s"]),r.normal())*(v*share)**.5 if not dr else d[p["f"]-26]*(v*share)**.5
        x+=b.setdefault(p["f"],r.normal())*(v*(1-share)*u)**.5+r.normal()*(v*(1-share)*(1-u))**.5+mu[p["g"]]
        n=p["L"][:,1]; y=r.binomial(n,1/(1+np.exp(-x-r.normal(0,line,len(n))))); o.append(dict(p,L=np.stack([y,n],1),y=int(y.sum())))
    return o
for lab,a in(("share .5, rest leaf .5",(.5,.5)),("share .5, no leaf",(.5,0)),("share 0, leaf .5",(0,.5)),("share .2 leaf .7",(.2,.7)),("share .8 leaf .5",(.8,.5)),("drift 4 leaves .5, leaf .5, no sheet",(.5,.5,4)),("drift 4 leaves .7, no leaf no sheet",(.7,0,4))):
    c=[];lf=[];st=[];wd=[];lt=[];md=[]
    for i in range(NS):
        Q=plant(*a); L=full(Mod(Q,(.5,)),sh,tt,uu); b=L.max(); pr=L.max((0,2,3)); ok=sh[pr>b-1.92]; c.append(ok.min()<=a[0]<=ok.max()); wd.append(ok.max()-ok.min()); md.append(sh[pr.argmax()]); st.append(2*(b-pr[0])); lf.append(2*(b-L[...,0].max())); lt.append(leaftest(prep(Q),2000,i)[1])
    lf=np.array(lf);st=np.array(st);print(f"{lab:40s} true share inside {np.mean(c):.2f}, mean width {np.mean(wd):.2f}, best share 10/50/90% {np.percentile(md,[10,50,90]).round(2)} | sheet gain >2.71 {np.mean(st>2.71):.2f}, >6.1 {np.mean(st>6.1):.3f} | leaf gain >2.71 {np.mean(lf>2.71):.2f}, >10 {np.mean(lf>10):.3f} | leaf redealing p<.05 {np.mean(np.array(lt)<.05):.2f}",flush=True)
