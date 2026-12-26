"""Own code, written without lib.score. S0 = percent of open bits the word frame saves on unseen sheets, base = plain shrunk counts."""
import os,sys,re,json,csv
for k in("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS"): os.environ.setdefault(k,"1")
sys.path[:0]=["twins/text","twins/attack"]
import numpy as np
from collections import Counter,defaultdict
O="twins/attack/"; PAIRS=[("C","S"),("k","t"),("l","r"),("p","f"),("T","K"),("m","g"),("P","F")]
NM=dict(C="ch",S="sh",T="cth",K="ckh",P="cph",F="cfh"); nm=lambda a,b:NM.get(a,a)+"/"+NM.get(b,b)
sg=lambda x:1/(1+np.exp(-x)); lo=lambda p:np.log(p/(1-p))
join=lambda w:w.replace("cth","T").replace("ckh","K").replace("cph","P").replace("cfh","F").replace("ch","C").replace("sh","S")
def eva(path,which=None):
    """battle texts -> pages (name,sheet,scribe,style,kind,[(words,top,end)])"""
    J=json.load(open("tinyai/zl.json",encoding="utf8"))["meta"]; out=[];cur=None;t=0;sh=""
    for l in open(path,encoding="utf8"):
        l=l.rstrip("\n")
        if l.startswith("@text"): t=int(l.split()[1]); continue
        if l.startswith("@sheet"): sh=l.split()[1]; continue
        if which is not None and t!=which: continue
        if l.startswith("@page"): n=l.split()[1]; m=J.get(n,{}); cur=(n,sh,str(m.get("H")),str(m.get("L")),str(m.get("I")),[]); out.append(cur); continue
        if l[:2] not in("P ","L ") or cur is None: continue
        w=[join(re.sub(r"@\d+;","?",re.sub(r"[{}']","",x))) for x in l[2:].split()]
        if l[0]=="P" and cur[5]: a=cur[5][-1]; cur[5][-1]=(a[0],a[1],True)
        cur[5].append((w,l[0]=="P",False))
    return out
def uses(T,a,b):
    """rows: prev, next, place, line place, top, page, scribe; frame; y; plus line number"""
    R=[]
    for pi,p in enumerate(T):
        for li,(ws,top,end) in enumerate(p[5]):
            for wi,w in enumerate(ws):
                for i,c in enumerate(w):
                    if c!=a and c!=b: continue
                    m=w.replace(b,a); pr=m[i-1] if i else "^"+(ws[wi-1][-1].replace(b,a) if wi else "|"); nx=m[i+1] if i+1<len(w) else "$"+(ws[wi+1][0].replace(b,a) if wi+1<len(ws) else "|")
                    R.append((pr,nx,(min(i,2),min(len(w)-1-i,2)),0 if wi==0 else 2 if wi==len(ws)-1 else 1,bool(top),pi,p[2],p[1],m[:i]+"_"+m[i+1:],c==b,li,wi))
    return R
class U:
    def __init__(s,T,a,b,rows=None):
        R=rows or uses(T,a,b); s.R=R; s.n=len(R); s.y=np.array([r[9] for r in R],float); col=lambda f:np.unique(np.array([str(f(r)) for r in R]),return_inverse=True)[1]
        s.k=[col(lambda r:r[0]),col(lambda r:r[1]),col(lambda r:(r[0],r[1])),col(lambda r:(r[0],r[1],r[2])),col(lambda r:(r[3],r[4])),col(lambda r:r[6]),]; s.page=col(lambda r:r[5]); s.fr=col(lambda r:r[8]); s.sheet=col(lambda r:r[7]); u=s.sheet.max()+1; s.fold=(np.random.default_rng(7).permutation(u)%8)[s.sheet]
def step(e,y,k,tr,a,it=6):
    """one shrunk number per group k, fitted on tr on top of e (log odds); a = pull toward zero"""
    n=k.max()+1; d=np.zeros(n)
    for _ in range(it): p=sg(e+d[k]); d+=np.clip((np.bincount(k[tr],(y-p)[tr],n)-a*d)/(np.bincount(k[tr],(p*(1-p))[tr],n)+a),-2,2)
    return e+d[k],d
def bits(e,y): return np.logaddexp(0,np.where(y==1,-e,e))/np.log(2)
AL=(.1,.3,1,3,10,30,1e6)
def S0(u,y=None,full=False):
    y=u.y if y is None else y; B=np.zeros(u.n);F=np.zeros(u.n);E=np.zeros(u.n);seen=np.zeros(u.n)
    c=np.bincount(u.page)[u.page]; m=y.mean()
    pg=lo((np.bincount(u.page,y)[u.page]-y+4*m)/(c-1+4))-lo(m)
    for f in range(8):
        te=u.fold==f; tr=~te
        if not te.any(): continue
        e=np.full(u.n,lo(np.clip(y[tr].mean(),.002,.998)))+.6*pg
        for _ in range(2):
            for k in u.k: e,_=step(e,y,k,tr,1.)
        # pull strength for frames: chosen on an inner split of the training sheets
        inn=tr&(u.fold==(f+1)%8); t2=tr&~inn; best=min(AL,key=lambda a:bits(step(e,y,u.fr,t2,a)[0],y)[inn].sum()); g,_=step(e,y,u.fr,tr,best)
        B[te]=bits(e,y)[te]; F[te]=bits(g,y)[te]; E[te]=e[te]; seen[te]=np.bincount(u.fr[tr],minlength=u.fr.max()+1)[u.fr[te]]
    ok=seen>=2; H=-(m*np.log2(m)+(1-m)*np.log2(1-m)); r=dict(n=u.n,share=m,S=100*(B[ok]-F[ok]).sum()/B[ok].sum(),left=100*F[ok].mean()/H,open=100*B[ok].mean()/H)
    p=sg(np.clip(E,-6,6)); nf=u.fr.max()+1; q=np.exp(np.bincount(u.fr,np.log(1-p),nf)); q1=np.exp(np.bincount(u.fr,np.log(p),nf)); r["R"]=((np.bincount(u.fr,y,nf)>0)&(np.bincount(u.fr,1-y,nf)>0)).sum()/(1-q-q1).sum()
    if full: r["E"]=np.clip(E,-6,6)
    return r
sh=lambda r:f"n {r['n']:6d} share {r['share']:.2f} S {r['S']:5.1f} left {r['left']:4.0f} R {r['R']:.2f}"
