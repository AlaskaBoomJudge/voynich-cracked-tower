import sys; sys.path.insert(0,"../order"); sys.argv=["x"]
from lib import *
import pages,stars
for ed in("ZL","IT"):
    pg=pages.setup(ed); D=pages.design(pg); u=[p["w"] for p in pg]
    for sd in(11,12): p,z,p1=D.test(u,np.random.default_rng(sd),3000); o=np.argsort(-z)[:3]; print(ed,"pages seed",sd,"looks",len(z),"p %.3f"%p,[(D.names[i],round(float(z[i]),1),round(float(p1[i]),4)) for i in o],flush=True)
    r=stars.setup(ed); E=stars.design(r); f,nm=stars.post(E.names); p,z,p1=E.test([x["w"] for x in r],np.random.default_rng(13),3000,f); print(ed,"stars",len(r),"p %.3f"%p,flush=True)
    # feature choice and grouping: 10 and 40 directions; picture kinds not removed
    for d in(10,40):
        X,Xa,Xb,N,_=feats(u,d); t=D.fit(X,Xa,Xb); O=D.null(np.random.default_rng(14),2000); m,s=O.mean(0),O.std(0); z=(t-m)/s; print(ed,"pages,",d,"directions: p %.3f"%((((O-m)/s).max(1)>=z.max()).mean()),D.names[int(z.argmax())],flush=True)
    # a setting per whole sheet, sheets in order inside the scribe (exploratory)
    rk={s:i for i,s in enumerate(sorted({(p["q"],p["b"]) for p in pg}))}; v=lambda k:[p[k] for p in pg]; S=[rk[p["q"],p["b"]] for p in pg]; q=lag(S); d=lag(v("pos")); nu=[eq(v("leaf")),eq(S),eq(v("q")),eq(v("side"))]+[np.exp(-d/t) for t in(3,10,30)]
    G=Design(v("g"),v("h"),nu,[((T,k),None,((q%T==0)&(q>0))*1. if k=="same" else np.cos(2*np.pi*q/T)) for T in range(2,13) for k in("same","smooth")],[len(x) for x in u]); p,z,_=G.test(u,np.random.default_rng(15),2000); print(ed,"one setting per sheet, T 2-12 sheets: p %.3f"%p,G.names[int(z.argmax())],flush=True)
