"""is the likelihood method honest? plants with the real page sizes: cover of the 95% range, false alarms for leaf and sheet, same for the redealing leaf test; also under drift"""
from data import *; from c_model import *; from b_perm import prep,leaftest
import sys
r=np.random.default_rng(11); P=[p for p in load(Bg) if p["n"]>0]; mu={"plantsB":1.44,"bathing":-.15,"stars":.55}
sh=np.array([0,.1,.2,.35,.5,.65,.8,.9,1]); tt=np.array([.6,.8,1.,1.2,1.45,1.8]); uu=np.array([0,.25,.5,.75,1.]); NS=1
def plant(share,u,dr=0,tot=1.,line=.5):
    o=[]; v=tot**2; a={};b={}
    if dr:
        F=np.arange(26,117); d=np.linalg.cholesky(np.exp(-np.abs(F[:,None]-F)/dr)+1e-9*np.eye(len(F)))@r.normal(size=len(F))
    for p in P:
        x=a.setdefault((p["g"],p["s"]),r.normal())*(v*share)**.5 if not dr else d[p["f"]-26]*(v*share)**.5
        x+=b.setdefault(p["f"],r.normal())*(v*(1-share)*u)**.5+r.normal()*(v*(1-share)*(1-u))**.5+mu[p["g"]]
        n=p["L"][:,1]; y=r.binomial(n,1/(1+np.exp(-x-r.normal(0,line,len(n))))); o.append(dict(p,L=np.stack([y,n],1),y=int(y.sum())))
    return o
