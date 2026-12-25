"""Place v picture. Learn plants-v-bathing recipe from scribe 2 (leaving out the sheet scored), then score every style-B page group, common picture kinds elsewhere in the book.
score = mean over words of the recipe log-odds for bathing; 0 = halfway"""
import numpy as np
from collections import defaultdict,Counter
from vload import *
from core import *
D=defaultdict(list)
for n,L in PG:
    m=meta.get(n,{})
    if m.get("L")!="B": continue
    D[m.get("H"),m.get("I"),m["Q"]+m.get("B","?")].append((n,[w for q,t in L if not t for w in q[1:-1] if "?" not in w]))
S={k:[w for _,u in v for w in u] for k,v in D.items()}; ks=[k for k in S if len(S[k])>=30]
X,F,V,keep=prepare([S[k] for k in ks]); isB=np.array([k[0]=="2" and k[1]=="B" for k in ks]); isH=np.array([k[0]=="2" and k[1]=="H" for k in ks])
def fit(tr):
    a=X[isB&tr].copy(); b=X[isH&tr].copy(); a=(a/a.sum(1)[:,None]).mean(0); b=(b/b.sum(1)[:,None]).mean(0); N=X[(isB|isH)&tr].sum(); D=X[(isB|isH)&tr].sum(0)/4
    return F@np.linalg.solve((F*D[:,None]).T@F+np.eye(F.shape[1])/.15**2,F.T@((a-b)*N/4)),np.log((a+2e-3)/(b+2e-3))
noq=np.array([w[0] not in "qa" for w in V])
print("sheet            words  recipe score  whole-word score  recipe score without words in q-,a-")
R=[]
for i,k in enumerate(ks):
    tr=np.arange(len(ks))!=i; r,w=fit(tr); x=X[i]/X[i].sum(); y=X[i]*noq; y=y/y.sum(); R.append((k,X[i].sum(),x@r,x@w,y@r))
for k,n,*z in sorted(R,key=str): print(f"{str(k):24s}{n:5.0f}",*(f"{v:7.2f}" for v in z),[p for p,_ in D[k]][:6])
print("sampling error of the recipe score, one page group = blocks of a page")
r,w=fit(np.ones(len(ks),bool))
for i,k in enumerate(ks):
    if k[1] in "SCT" : v=(X[i]@r**2)/X[i].sum()-(X[i]@r/X[i].sum())**2; print(k,"se %.3f"%np.sqrt(v/X[i].sum()),"by page",*("%s %.2f"%(p,np.mean([r[V.index(a)] for a in u])) for p,u in D[k] if len(u)>40))
