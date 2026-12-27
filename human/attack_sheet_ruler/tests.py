"""Fast copies of the two published tests, plus fairer effect sizes. A page value is an angle in degrees (180 = 0) unless circ=False."""
import re,json,numpy as np; from collections import defaultdict
I={}
for r in open("data/raw/zl/ZL3b-n.txt",encoding="utf8",errors="replace"):
    m=re.match(r"^<(f\d+[rv]\d?)>\s*<!(.*?)>",r)
    if m: I[m[1]]=dict(re.findall(r"\$([A-Z])=(\w)",m[2]))
fo=lambda p:int(re.match(r"f(\d+)",p)[1]); S=lambda p:(I[p]["Q"],I[p]["B"]); gap=lambda a,b:(a-b+90)%180-90
def cm(v): return np.degrees(np.angle(np.exp(2j*np.radians(np.asarray(v,float))).mean()))/2
def leaves(V,circ=True,extra=lambda p:""):
    """-> leaf means {(sheet,leaf,label)}; label = hand label, optionally with picture type etc."""
    L=defaultdict(list)
    for p,v in V.items():
        if p in I and I[p].get("B") and I[p].get("H"): L[S(p),fo(p),I[p]["H"]+extra(p)].append(v)
    return {k:(cm if circ else np.mean)(v) for k,v in L.items()}
class A:
    """same sheet against other sheets of the same quire and label"""
    def __init__(s,ks,circ=True):
        s.ks=list(ks); G=defaultdict(list); [G[k[0][0],k[2]].append(i) for i,k in enumerate(s.ks)]; s.G=list(G.values()); s.circ=circ; P=[(i,j,g) for g,q in enumerate(s.G) for a,i in enumerate(q) for j in q[a+1:]]; s.i,s.j,s.g=(np.array([p[c] for p in P]) for c in range(3)); s.lab=np.array([hash(k[0]) for k in s.ks]); s.same=s.lab[s.i]==s.lab[s.j]
    def d(s,v): d=v[s.i]-v[s.j]; return np.abs(gap(d,0)) if s.circ else np.abs(d)
    def pub(s,d,same): return d[~same].mean()-d[same].mean()
    def fair(s,d,same):
        """inside each quire-label group: average other minus average same; groups weighted by number of same-sheet pairs; groups without both kinds do not count"""
        n=len(s.G); a=np.bincount(s.g,d*same,n); na=np.bincount(s.g,same,n); b=np.bincount(s.g,d*~same,n); nb=np.bincount(s.g,~same,n); k=(na>0)&(nb>0); return ((b[k]/nb[k]-a[k]/na[k])*na[k]).sum()/na[k].sum()
    def shuf(s,n,r):
        out=np.empty((n,len(s.i)),bool); l=s.lab.copy()
        for t in range(n):
            for q in s.G: l[q]=s.lab[q][r.permutation(len(q))]
            out[t]=l[s.i]==l[s.j]
        return out
    def p(s,v,sh,f="pub"):
        d=s.d(v); f=getattr(s,f); o=f(d,s.same); return o,(1+sum(f(d,q)>=o-1e-12 for q in sh))/(1+len(sh))
    def boot(s,v,n,r):
        """redraw whole sheets inside each quire-label group; pairs weighted by how often both sheets came up. Same sheet drawn twice gives no 'other' pair."""
        d=s.d(v); pub=[];fair=[];sm=[];ot=[]; ng=len(s.G)
        # sheets redrawn within the whole set, weight per sheet
        u=np.unique(s.lab); ix={a:i for i,a in enumerate(u)}; li=np.array([ix[a] for a in s.lab])
        for _ in range(n):
            w=np.bincount(r.integers(0,len(u),len(u)),minlength=len(u)); W=np.where(s.same,w[li[s.i]],w[li[s.i]]*w[li[s.j]]); a=(d*W)[s.same].sum()/max(W[s.same].sum(),1); b=(d*W)[~s.same].sum()/max(W[~s.same].sum(),1); sm.append(a); ot.append(b); pub.append(b-a)
        return np.array(sm),np.array(ot),np.array(pub)
KIND={"face":[("1r","2v"),("1v","2r")],"leaf":[("1r","1v"),("2r","2v")],"neither":[("1r","2r"),("1v","2v")]}; NM=("1r","1v","2r","2v")
mid=defaultdict(set)
for p in I:
    if I[p].get("B"): mid[S(p)].add(fo(p))
inner=lambda k:max(mid[k])-min(mid[k])==1
def build(V,keep=lambda p:True):
    X=defaultdict(dict)
    for p,v in V.items():
        if not re.match(r"^f\d+[rv]$",p) or p not in I or not I[p].get("B") or not I[p].get("H") or not keep(p): continue
        m=sorted(mid[S(p)])
        if len(m)==2: X[S(p)+(I[p]["H"],)][("1" if fo(p)==m[0] else "2")+p[-1]]=v
    return X
def pairs(M,circ=True):
    """M sheets x 4 pages (nan = missing) -> sheets x 3 kinds x 2 pairs"""
    f=(lambda a,b:np.abs(gap(a,b))) if circ else (lambda a,b:np.abs(a-b)); return np.stack([np.stack([f(M[...,NM.index(a)],M[...,NM.index(b)]) for a,b in KIND[k]],-1) for k in KIND],-2)
def B(M,r,n=2000,circ=True,boot=True):
    """published faces test: complete sheets only, each sheet's pairing drawn at random. Also redrawn-sheet ranges over all sheets."""
    D=pairs(M,circ); full=np.isfinite(D).all((1,2)); w=D[full].sum(-1); c=r.integers(0,3,(n,len(w))); t=w[:,0].sum(); p=(1+(w[np.arange(len(w)),c].sum(1)<=t+1e-9).sum())/(1+n); o=dict(p=p,full=len(w),best=np.bincount(w.argmin(1),minlength=3),m=np.nanmean(D,(0,2)))
    if boot:
        i=r.integers(0,len(D),(n,len(D))); q=np.nanmean(D[i],axis=(1,3)); o["ci"]=np.percentile(q,[2.5,97.5],0); o["dl"]=np.percentile(q[:,1]-q[:,0],[2.5,97.5]); o["dn"]=np.percentile(q[:,2]-q[:,0],[2.5,97.5]); e=np.nanmean(D[:,1:],(1,2))-np.nanmean(D[:,0],1); o["others"]=np.nanmean(D[:,1:])-np.nanmean(D[:,0]); o["dO"]=np.percentile(np.nanmean(D[i][:,:,1:],axis=(1,2,3))-q[:,0],[2.5,97.5])
    return o
mat=lambda X:(sorted(X),np.array([[X[k].get(n,np.nan) for n in NM] for k in sorted(X)],float))
