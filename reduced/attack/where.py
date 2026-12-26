"""Where did the room for the p words come from? Missing on first lines, by kind of word, per scribe and style. p share of each fall."""
import sys; sys.path.insert(0,"reduced/attack")
from ptlib import *
G={"k words":lambda w:"k" in w and "K" not in w and "T" not in w,"t words":lambda w:"t" in w and "k" not in w and "K" not in w and "T" not in w,"cth, ckh":lambda w:"T" in w or "K" in w,"no tall sign":lambda w:not set(w)&set("ktTK")}
for src in("ZL","IT"):
    P=pages(src); q=lambda x:np.quantile(x,[.025,.975])
    for st in("all","1A","2B","3B"):
        W=World([g for g in P if st in("all",g["st"])],ns=2000); np9=sum(map(len,W.p)); n8=sum(W.n8); N=W.nT.sum(); R=W.classes(G); p9=np.array([[len(a)+b,n] for a,b,n in zip(W.p,W.n8,W.nT)],float); bp=W.boot(p9)
        print(f"{src} {st}: first-line words {N}, new words with p, f, cph, cfh {np9+n8}")
        for n,x in R.items():
            e,o=x.sum(0); b=W.boot(x); d=q(b[:,0]-b[:,1]); ev=1-p9[:,0].sum()/N; bev=1-bp[:,0]/bp[:,1]; d2=q(b[:,0]*bev-b[:,1]); print(f"    {n:13s} expected {e:5.0f} seen {o:5.0f}: missing {e-o:+5.0f} [{d[0]:+.0f},{d[1]:+.0f}] = {100*(e-o)/(np9+n8):4.0f}% of the new words | beyond an even thinning {ev*e-o:+5.0f} [{d2[0]:+.0f},{d2[1]:+.0f}]")
