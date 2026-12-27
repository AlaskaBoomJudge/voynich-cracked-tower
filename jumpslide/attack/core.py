"""Skeptic's own measure: no pieces. Every two words of a sheet are compared, sorted by true line distance
(also counted through the page turn), by paragraph, and optionally with equal words left out."""
import sys,re; sys.path[:0]=["choice","order"]
import base as b, numpy as np; from lib import groups,M as META; from collections import Counter,defaultdict
for n,m in b.META.items():
    if n in META: m["H"]="1"
G={g:{s:[n for n,_ in p] for s,p in x.items()} for g,x in groups().items()}; SG=list(G)
SH={g[:9].strip():g for g in G}; BL={n:(g,s) for g,x in G.items() for s,p in x.items() for n in p}
def load(src):
    """page -> list of (words, paragraph number, true line number), all lines"""
    o={}
    for n,L in dict(b.load(src)).items():
        if n in BL:
            p=0;q=[]
            for i,l in enumerate(L): p+=bool(l["top"]); q.append((l["w"],p,i,bool(l["top"])))
            o[n]=q
    return o
TALL="ktpfTKPF"; CH=["k/t","ch/sh","aiin/ain","o/a after tall","e/ee","qo/o"]
def ch(w):
    x=np.zeros((6,2)); x[0]=w.count("k"),w.count("t"); x[1]=w.count("C"),w.count("S")
    if w.endswith("aiin"): x[2,0]=1
    elif w.endswith("ain"): x[2,1]=1
    for p,q in zip(w,w[1:]):
        if p in TALL and q in "oa": x[3,"oa".index(q)]+=1
    for e in re.findall("e+",w): x[4,int(len(e)>1)]+=1
    if w[:2]=="qo": x[5,0]=1
    elif w[0]=="o": x[5,1]=1
    return x
_c={}
def cch(w):
    if w not in _c: _c[w]=ch(w)
    return _c[w]
def tokens(P,tops=False):
    T=[]
    for n,L in P.items():
        N=len(L)
        for ws,p,i,top in L:
            if top and not tops: continue
            for w in ws[1:-1]:
                if "?" not in w and w: T.append((n,p,i,min(int(5*i/N),4),w))
    return T
def feats(T,use="both",pos=True):
    """residual vector per word; expectation from OTHER sheets of the section, by fifth of the page"""
    A=np.array([cch(t[4]) for t in T]); m=A.sum(2); y=A[:,:,0]; sec=np.array([SG.index(BL[t[0]][0]) for t in T]); q=np.array([t[3] for t in T]); sh=np.array([hash(BL[t[0]]) for t in T]); X=np.zeros((len(T),6)); 
    pr=[]; V=None
    if use!="choices":
        W=sorted({t[4] for t in T}); ix={w:i for i,w in enumerate(W)}; wi=np.array([ix[t[4]] for t in T]); pc=[Counter(map("".join,zip("^"+w,w+"$"))) for w in W]; f=Counter()
        cw=np.bincount(wi)
        for c,k in zip(pc,cw):
            for x,v in c.items(): f[x]+=v*k
        V=[x for x,_ in f.most_common(120)]; Q=np.array([[c[v] for v in V] for c in pc],float)[wi]; nn=np.array([len(w)+1 for w in W],float)[wi]; R=np.zeros_like(Q)
    for g in range(len(SG)):
        J=sec==g
        if not J.any(): continue
        P0=y[J].sum(0)/np.maximum(m[J].sum(0),1); sd=np.sqrt(np.maximum(P0*(1-P0)*m[J].mean(0),1e-6)*6)
        for k in range(5 if pos else 1):
            K=J&(q==k) if pos else J
            Sy,Sm=y[K].sum(0),m[K].sum(0)
            if use!="choices": SQ,SN=Q[K].sum(0),nn[K].sum()
            for s in np.unique(sh[K]):
                U=K&(sh==s); X[U]=(y[U]-m[U]*(Sy-y[U].sum(0)+2*P0)/(Sm-m[U].sum(0)+2))/sd
                if use!="choices": R[U]=Q[U]-nn[U][:,None]*(SQ-Q[U].sum(0))/(SN-nn[U].sum())
        if use!="choices": R[J]/=np.sqrt(np.maximum(Q[J].mean(0),1e-4)*len(V)*nn[J].mean()/1.0)*1.0
    return X if use=="choices" else R if use=="pairs" else np.hstack([X,R])
BINS=[1,3,6,11,21,31,99]; NB=len(BINS)-1
def acc(P,use="choices",pos=True,noself=False,cols=None,tops=False):
    """sheet -> dict kind -> (NB x 2) sums and numbers. kinds: same (same paragraph), diff (other paragraph, same page), turn"""
    T=tokens(P,tops); X=feats(T,use,pos); X=X if cols is None else X[:,cols]; by=defaultdict(list); [by[BL[t[0]]].append(i) for i,t in enumerate(T)]; wid={}; ln={n:len(L) for n,L in P.items()}
    w=np.array([wid.setdefault(t[4],len(wid)) for t in T]); li=np.array([t[2] for t in T]); pa=np.array([t[1] for t in T]); D={}
    for s,ix in by.items():
        ix=np.array(ix); pg=np.array([T[i][0] for i in ix]); d={}
        def put(k,a,c,dist,ok=None):
            S=X[a]@X[c].T; o=np.ones(S.shape,bool) if ok is None else ok
            if noself: o=o&(w[a][:,None]!=w[c][None])
            bi=np.searchsorted(BINS,dist,side="right")-1; o=o&(bi>=0)&(bi<NB); q=d.setdefault(k,np.zeros((NB,2))); q[:,0]+=np.bincount(bi[o],S[o],NB); q[:,1]+=np.bincount(bi[o],minlength=NB)
        for n in np.unique(pg):
            a=ix[pg==n]; dd=li[a][None]-li[a][:,None]; same=pa[a][None]==pa[a][:,None]; put("same",a,a,dd,same&(dd>0)); put("diff",a,a,dd,~same&(dd>0))
            if re.fullmatch(r"f\d+r",n) and n[:-1]+"v" in pg:
                c=ix[pg==n[:-1]+"v"]; put("turn",a,c,li[c][None]+(ln[n]-li[a])[:,None])
        for a0,c0 in [(x,y) for x in np.unique(pg) for y in np.unique(pg) if x<y and re.sub(r"\D.*","",x[1:])!=re.sub(r"\D.*","",y[1:])]:
            a,c=ix[pg==a0],ix[pg==c0]; put("leaf",a,c,np.ones((len(a),len(c)),int))
        if "same" in d: d["in"]=d["same"]+d["diff"]
        D[s]=d
    return D
def mean(D,k,g=None): 
    q=sum(d[k] for s,d in D.items() if k in d and (g is None or s[0]==g)); return np.where(q[:,1]>0,q[:,0]/np.maximum(q[:,1],1),np.nan)*1e3
def diff(D,k1,k2,g=None,bins=range(NB),bins2=None,mn=30):
    """per sheet: k1 minus k2 at the same line distance (or bins against bins2 pooled)"""
    v=[];W=[];S=[]
    for s,d in D.items():
        if (g and s[0]!=g) or k1 not in d or k2 not in d: continue
        if bins2 is None:
            x=0;t=0
            for i in bins:
                (a,n),(c,m)=d[k1][i],d[k2][i]
                if n>=mn and m>=mn: h=1/(1/n+1/m); x+=h*(a/n-c/m); t+=h
        else:
            a,n=d[k1][list(bins)].sum(0);c,m=d[k2][list(bins2)].sum(0); t=1/(1/n+1/m) if min(n,m)>=mn else 0; x=t*(a/n-c/m) if t else 0
        if t: v.append(x/t*1e3);W.append(t**.5);S.append(s)
    return np.array(v),np.array(W),S
def test(v,w,rng,B=4000):
    if len(v)<3: return np.nan,1.,len(v)
    w=w/w.sum(); o=(v*w).sum(); n=len(v)
    s=np.array(np.meshgrid(*[[-1,1]]*n)).reshape(n,-1).T if n<=11 else rng.choice([-1,1],(B,n)); z=(s*(v*w)).sum(1); return o,((z>=o-1e-12).sum()+(n>11))/(len(z)+(n>11)),n
