# At what level does the spelling change: page, leaf, sheet, quire, section, slow drift, style, scribe?
# Products of centred page averages: for two different sets of words this is an unbiased measure of what they share.
from cliff2 import *
from scipy.optimize import nnls
import re
R=[]; run=0; pk=None
for n,L in PG:
    m=meta.get(n,{}); ls=[l[0][1:-1] for l in L if not l[1]]; ls=[l for l in ls if l]
    if "H" not in m or sum(map(len,ls))<30: continue
    lf=int(re.match(r"f(\d+)",n)[1]); k=m["I"]; 
    R.append(dict(n=n,leaf=lf,kind=k,sty=m.get("L","?"),h=m["H"],q=m["Q"],s=m["Q"]+m.get("B","?"),a=[w for l in ls[::2] for w in l],b=[w for l in ls[1::2] for w in l]))
for r in R:
    if r["kind"]!=pk: run+=1; pk=r["kind"]
    r["run"]=run
lv=sorted({r["leaf"] for r in R}); rk={l:i for i,l in enumerate(lv)}; n=len(R); print(n,"pages")
vocab=sorted({w for r in R for w in r["a"]+r["b"]}); ix={w:i for i,w in enumerate(vocab)}; G=np.array([f6[w] for w in vocab],float)
base=np.zeros(len(vocab)); 
for r in R:
    for w in r["a"]+r["b"]: base[ix[w]]+=1
base/=base.sum(); mu=base@G; sd=np.sqrt(base@(G-mu)**2)+1e-9; keep=sd>.05; G=((G-mu)/sd)[:,keep]
g=lambda k:np.array([[a[k]==b[k] for b in R] for a in R],float)
d=np.array([[abs(rk[a["leaf"]]-rk[b["leaf"]]) for b in R] for a in R],float)
NM=["scribe","style A/B","kind of picture","quire","slow drift","sheet","leaf","page alone"]
LV=[g("h"),g("sty"),g("kind"),g("q"),np.exp(-d/8),g("s"),g("leaf"),np.eye(n)]
def fit(WA,WB):
    A=np.array([w@G/max(1,w.sum()) for w in WA]); B=np.array([w@G/max(1,w.sum()) for w in WB]); na,nb=WA.sum(1),WB.sum(1); T=(WA+WB)@G/(na+nb)[:,None]; m0=T.mean(0); N=na+nb
    P=(T-m0)@(T-m0).T/G.shape[1]; W=np.sqrt(np.outer(N,N)); np.fill_diagonal(P,((A-m0)*(B-m0)).mean(1)); np.fill_diagonal(W,2*np.sqrt(na*nb))
    return P,W
iu=np.triu_indices(n)
def solve(P,W,w=None):
    X=np.array([l[iu] for l in LV]+[np.ones(len(iu[0]))]+[-np.ones(len(iu[0]))]).T; ww=np.sqrt(W[iu]); ww=ww*np.where(iu[0]==iu[1],3,1)
    if w is not None: ww=ww*np.sqrt(np.outer(w,w)[iu])
    return nnls(X*ww[:,None],P[iu]*ww)[0][:len(LV)]
cnt=lambda k:np.array([np.bincount([ix[w] for w in r[k]],minlength=len(vocab)) for r in R],float)
CA,CB=cnt("a"),cnt("b"); P,W=fit(CA,CB); real=solve(P,W); sheets=sorted({r["s"] for r in R}); bs=[]
for _ in range(200):
    c=Counter(rng.choice(len(sheets),len(sheets))); w=np.array([c[sheets.index(r["s"])] for r in R],float); bs.append(solve(P,W,w))
bs=np.array(bs); sh=lambda v:100*v/max(1e-12,v.sum())
def show(t,v): print(f"{t:26s}"+" ".join(f"{x:6.0f}" for x in v),flush=True)
print("share of all page-to-page difference, %"); print(" "*26+" ".join(f"{x[:6]:>6s}" for x in NM))
show("VOYNICH",sh(real)); q=np.array([sh(b) for b in bs]); show("  low (95%)",np.percentile(q,2.5,0)); show("  high (95%)",np.percentile(q,97.5,0))
# fakes: same pages, same sizes, real words, but the mix is tilted at a chosen level only
ev,U=np.linalg.eigh((G*base[:,None]).T@G); Y=G@U[:,-8:]; Y=(Y-base@Y)/np.sqrt(base@(Y-base@Y)**2); NA,NB=CA.sum(1).astype(int),CB.sum(1).astype(int); scale=None
def fake(mix,amp):
    u=np.zeros((n,8))
    for lev,s in mix.items():
        K=LV[NM.index(lev)]+1e-6*np.eye(n); C=np.linalg.cholesky(K+1e-6*np.eye(n)); u+=np.sqrt(s)*C@rng.standard_normal((n,8))
    a=[];b=[]
    for i in range(n):
        p=base*np.exp(amp*Y@u[i]); p/=p.sum(); a.append(rng.multinomial(NA[i],p)); b.append(rng.multinomial(NB[i],p))
    return np.array(a,float),np.array(b,float)
print("fakes (average of 12; each has the change put in at one known level)")
for t,mix in [("page key",{"page alone":1}),("leaf key",{"leaf":1}),("sheet key",{"sheet":1}),("quire key",{"quire":1}),("kind of picture",{"kind of picture":1}),("slow drift",{"slow drift":1}),("style A/B + drift",{"style A/B":.6,"slow drift":.4}),("style + kind + page",{"style A/B":.5,"kind of picture":.3,"page alone":.2})]:
    amp=np.sqrt(real.sum())*1.0; o=np.array([sh(solve(*fit(*fake(mix,amp)))) for _ in range(12)]); show(t,o.mean(0)); show("   spread",o.std(0))
np.savez("pixels/isolate.npz",P=P,W=W,real=real,bs=bs)
# same scribe and style only
print("inside one scribe and style:"); keepLV=LV
for h,s in(("1","A"),("2","B"),("3","B")):
    I=np.array([i for i,r in enumerate(R) if r["h"]==h and r["sty"]==s]); 
    f=lambda c:np.mean([P[a,b] for a in I for b in I if a<b and c(R[a],R[b])] or [np.nan])
    print(h,s,len(I),"same page %.4f"%np.mean(np.diag(P)[I]),"same leaf %.4f"%f(lambda a,b:a["leaf"]==b["leaf"]),"same sheet, other leaf %.4f"%f(lambda a,b:a["s"]==b["s"] and a["leaf"]!=b["leaf"]),"neighbour leaf, other sheet %.4f"%f(lambda a,b:a["s"]!=b["s"] and abs(rk[a["leaf"]]-rk[b["leaf"]])==1),"far, same kind %.4f"%f(lambda a,b:a["kind"]==b["kind"] and abs(rk[a["leaf"]]-rk[b["leaf"]])>8),"far, other kind %.4f"%f(lambda a,b:a["kind"]!=b["kind"] and abs(rk[a["leaf"]]-rk[b["leaf"]])>8))
