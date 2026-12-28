"""Do the letters of a key word add up to a place in the line? Rules in PROTOCOL.md.
 run.py plant N    planted texts, N processes (no real result is computed) -> out_plant.json
 run.py real ZL N  /  run.py real IT N   -> out_ZL.json, out_IT.json
 run.py show       tables"""
import sys,json,os; import numpy as np, scipy.sparse as sp; from collections import Counter
sys.path[:0]=["oneword","cleancore"]; O="lettersum/"; W=64; DD=.25
KINDS=["S2 first sign","S1 five signs","full sum"]; FORMS=["A own first word","B paragraph line 1, word j","C page line 1, word j","D whole paragraph line 1"]
def load(ver):
    import run as R,core
    L=json.load(open(f"oneword/cache/text_zz_{ver}.json",encoding="utf8")); B=json.load(open(f"oneword/cache/bits_zz_{ver}.json")); c=R.cells(L,[B,R.count_bits(L)])
    par=-1;pg=-1; m=mp=0
    for i,x in enumerate(L):
        new=i==0 or L[i-1]["p"]!=x["p"]
        if new: pg+=1; p0=i
        if new or x["top"]: par+=1; q0=i
        x.update(par=par,pn=pg,m=i-q0,mp=i-p0,q0=q0,p0=p0,n=len(x["w"])); s,b,fol=core.SH[x["p"]]; import re
        leaf=fol.index(int(re.match(r"f(\d+)",x["p"])[1])); x["side"]=f"{s} {(leaf+('v' in x['p']))%2}"
    Z=np.full((len(L),14),np.nan); Z[c["a"],c["j"]]=c["Z"][0]; return L,Z
def ids(v): return np.unique(np.array([str(x) for x in v]),return_inverse=True)[1]
class Data:
    """everything that does not depend on the oddness values or on shuffles"""
    def __init__(s,L):
        s.L=L; s.n=np.array([x["n"] for x in L]); cn=Counter("".join("".join(w for w,y in zip(x["w"],x["why"]) if "U" not in y) for x in L)); s.sg=[c for c,k in cn.most_common() if k>=10]; ix={c:i for i,c in enumerate(s.sg)}
        sh=ids([x["s"] for x in L]); b=ids([x["b"] for x in L]); g=np.random.default_rng(100); h=np.zeros(sh.max()+1,int); k=0
        for bl in range(b.max()+1):
            for i in g.permutation(np.unique(sh[b==bl])): h[i]=k%2; k+=1
        s.h=h[sh]; s.pg=np.array([x["pn"] for x in L]); s.b=b; s.top=np.array([x["m"]==0 for x in L]); s.mp=np.array([min(x["m"],3) for x in L]); s.F={}
        good=lambda i,j:j<len(L[i]["w"]) and "U" not in L[i]["why"][j]
        for f in range(4):
            K=[];own=np.full(len(L),-1); row={}
            for i,x in enumerate(L):
                if f==0 and good(i,0): w=x["w"][0];k=i
                elif f in(1,2):
                    m,q=(x["m"],x["q0"]) if f==1 else (x["mp"],x["p0"])
                    if m<1 or not good(q,m-1): continue
                    w=L[q]["w"][m-1];k=i
                elif f==3 and x["m"]>0:
                    q=x["q0"];k=q
                    if any("U" in y for y in L[q]["why"]): continue
                    w="".join(L[q]["w"])
                else: continue
                if k not in row: row[k]=len(K); K.append(w)
                own[i]=row[k]
            C=np.array([[w.count(c) for c in s.sg] for w in K],np.int32); first=np.array([ix.get(w[0],len(s.sg)) for w in K]); s.F[f]=dict(K=K,C=C,first=first,own=own)
        s.end=end=np.array([x["end"] for x in L]); s.use={"odd":(s.n>=5)&(s.n<=14),"fit":~end&(s.n>1),"sec":~end&(s.n>1)}
    def rows(s,f,chk):
        """rows = key words with at least one usable line below; group = which key words may be exchanged"""
        F=s.F[f]; u=s.use[chk]&(F["own"]>=0); i=np.where(u)[0]; r,own=np.unique(F["own"][i],return_inverse=True); a=np.zeros(len(r),int); a[own]=i
        if chk=="odd": g=[s.b[a],s.n[a],s.top[a]] if f<3 else [s.b[a]]
        elif chk=="fit": g=[s.pg[a],s.top[a]]
        else: g=[s.b[a],s.mp[a]] if f<3 else [s.b[a]]
        g=ids(zip(*g)); return dict(i=i,own=own,r=r,g=g,h=s.h[a],A=sp.csr_matrix((np.ones(len(i)),(own,np.arange(len(i)))),(len(r),len(i))))
def oddmat(s,Z,f):
    """line x place: oddness with line mean and place-in-line-of-this-length mean taken out; [from start, from end]"""
    Z=Z.copy(); Z[:,0]=np.nan
    if f==0: Z[:,1]=np.nan
    with np.errstate(all="ignore"):
        import warnings; warnings.simplefilter("ignore"); Z=Z-np.nanmean(Z,1,keepdims=True)
        for n in range(5,15): Z[s.n==n]-=np.nanmean(Z[s.n==n],0)
        Z/=np.nanstd(Z)
    o=[]
    for d in(0,1):
        E=np.zeros((len(Z),W));N=np.zeros((len(Z),W)); 
        for v in range(1,15):
            j=np.full(len(Z),v-1) if d==0 else s.n-v; ok=(j>=0)&(j<14); q=np.full(len(Z),np.nan); q[ok]=Z[np.where(ok)[0],j[ok]]; m=~np.isnan(q); E[m,v]=q[m];N[m,v]=1
        o.append((E,N))
    return o
def over(s): return (s.n[:,None]<np.arange(W)[None]).astype(float)
def bad(s,kind,f,V): V=V.copy(); V[:,0]=kind==2; V[:,1]=np.where(f==0,1.,V[:,1]); return V
def fitmats(R,V):
    """D = expected overshoots under exchange inside the group, minus real ones; its variance; training likelihood"""
    v=V[R["i"]]; g=R["g"][R["own"]]; ng=g.max()+1; G=sp.csr_matrix((np.ones(len(g)),(g,np.arange(len(g)))),(ng,len(g))); P=(G@v)/np.maximum(np.bincount(g,minlength=ng),1)[:,None]; P=P[g]; e=.02; q=e+(1-e)*P
    l=np.where(v>0,np.log(e/q)-.5,np.log((1-e)/(1-np.minimum(q,.995)))); OR=R["A"]@v; H=sp.csr_matrix((np.ones(len(R["g"])),(R["g"],np.arange(len(R["g"])))),(R["g"].max()+1,len(R["g"]))); c=np.bincount(R["g"])[:,None]; mu=(H@OR)/c; va=(H@(OR**2))/c-mu**2; return mu[R["g"]]-OR,va[R["g"]],R["A"]@l,OR
class Sig:
    """key rows of one half, same sign counts put together"""
    def __init__(s,C):
        s.C,s.u=np.unique(C,axis=0,return_inverse=True); s.u=s.u.ravel(); s.A=sp.csr_matrix((np.ones(len(C)),(s.u,np.arange(len(C)))),(len(s.C),len(C))); s.k=s.C.shape[1]; t=s.C.T; sg,r=np.nonzero(t); s.nr=r.astype(np.int32); s.nc=t[sg,r].astype(np.int32); s.st=np.r_[0,np.cumsum(np.bincount(sg,minlength=s.k))]; s.has=np.where(np.diff(s.st)>0)[0]
def search(G,M,kind,rng,ch=6,sw=(30,45),T0=25):
    """annealed Gibbs search for the table with the highest training likelihood"""
    n=sw[kind-1]; T=np.r_[np.geomspace(T0,.6,n-4),[.01]*4]; M=(G.A@M).astype(np.float32); f=M.ravel(); base=np.arange(len(M),dtype=np.int32)*W; best=(-1e9,None); nv=11 if kind==1 else 10; vals=np.arange(nv,dtype=np.int32)
    for c in range(ch):
        t=np.zeros(G.k,np.int32); S=np.zeros(len(M),np.int32)
        if kind==2: t[rng.choice(G.has,8,False)]=rng.integers(1,5,8); S=(G.C@t).astype(np.int32)
        slot=[-1]*5
        for q in range(n):
            for k in (range(5) if kind==1 else rng.permutation(G.has)):
                if kind==1:
                    if slot[k]>=0: S=S-t[slot[k]]*G.C[:,slot[k]]; t[slot[k]]=0; slot[k]=-1
                    b0=f[base+np.minimum(S,W-1)]; r=G.nr; X=f[base[r][:,None]+np.minimum(S[r][:,None]+G.nc[:,None]*vals[1:],W-1)]-b0[r][:,None]; D=np.zeros((G.k,nv),np.float32); D[G.has,1:]=np.add.reduceat(X,G.st[G.has],0); D[t>0]=-1e9; D[:,0]=-1e9; D[0,0]=0 
                    y=D.ravel()/T[q]; p=np.exp(np.maximum(y-y.max(),-60)); z=int(np.searchsorted(np.cumsum(p),rng.random()*p.sum())); s,v=divmod(min(z,len(p)-1),nv)
                    if v: t[s]=v; slot[k]=s; S=S+v*G.C[:,s]
                else:
                    a,b=G.st[k],G.st[k+1]; r=G.nr[a:b]; cn=G.nc[a:b]; S0=S[r]-t[k]*cn; y=f[base[r][:,None]+np.minimum(S0[:,None]+cn[:,None]*vals,W-1)].sum(0)/T[q]; p=np.exp(np.maximum(y-y.max(),-60)); v=min(int(np.searchsorted(np.cumsum(p),rng.random()*p.sum())),nv-1); t[k]=v; S[r]=S0+v*cn
        o=float(f[base+np.minimum(S,W-1)].sum())
        if o>best[0]: best=(o,t.copy())
    return best
def first_table(fs,M,k):
    A=sp.csr_matrix((np.ones(len(fs)),(fs,np.arange(len(fs)))),(k+1,len(fs)))@M; t=1+A[:,1:13].argmax(1); return float(A[np.arange(k+1),t].sum()),t
def sums(F,r,kind,t): return t[F["first"][r]] if kind==0 else np.minimum(F["C"][r]@t,W-1)
def fixed(s): return [np.array([d.get(c,0) for c in s.sg]) for d in({"i":1},{"i":1,"l":5,"o":10},{"i":1,"d":5,"y":10})]
def one(s,f,kind,chk,R,keys,tb,rng,ch=6,fast=None):
    """learn on one half, score on the other, both ways. keys: key row used by each row. tb: list (direction) of (score, variance, training likelihood)"""
    F=s.F[f]; num=[0,0];var=[0,0]; pick=np.zeros(len(keys),int); T=[]
    for tr in(0,1):
        a=np.where(R["h"]==tr)[0]; e=np.where(R["h"]!=tr)[0]; b=None; G=Sig(F["C"][keys[a]]) if kind else None
        nl=np.asarray(R["A"][a].sum())
        for d,(E,N,Q,B) in enumerate(tb):
            for lam in(1.5,4,12):   # held to 5% of training lines past the end (or without a place, full sums)
                q=Q[a]-lam*B[a]; x=first_table(F["first"][keys[a]],q,len(s.sg)) if kind==0 else search(G,q,kind,rng,ch)
                if B[a,sums(F,keys[a],kind,x[1])].sum()<=.05*nl: break
            b=(x[0],d,x[1]) if b is None or x[0]>b[0] else b
        d,t=b[1:]; S=sums(F,keys[e],kind,t); num[tr]=tb[d][0][e,S].sum(); var[tr]=tb[d][1][e,S].sum(); pick[e]=S; T.append((d,t.tolist()))
    z=sum(num)/np.sqrt(sum(var)+1e-9); return z,[num[k]/np.sqrt(var[k]+1e-9) for k in(0,1)],pick,T
def tables(s,f,kind,chk,R,Z=None,om=None):
    V=bad(s,kind,f,over(s)); i=R["i"]; A=R["A"]
    B=A@(V[i]*(~s.end[i][:,None] if f==3 else 1))
    if chk=="odd": return [(A@E[i],A@N[i],A@(DD*E[i]-DD*DD/2*N[i]),B) for E,N in (om or oddmat(s,Z,f))]
    D,va,l,_=fitmats(R,over(s)); return [(D,va,l,B)]
def permg(g,rng): p=np.empty(len(g),int); p[np.argsort(g,kind="stable")]=np.lexsort((rng.random(len(g)),g)); return p
def allcols(s,Z,rng,b,ch=6,Kp=None,sec=True,keep=False):
    """all columns for one shuffle (b>0) or the text itself (b=0)"""
    o={}; more={}
    for f in range(4):
        om=oddmat(s,Z,f)
        for chk in("odd","fit","sec") if sec else("odd","fit"):
            R=s.rows(f,chk); r=R["r"] if Kp is None else Kp[f,chk]; keys=r[permg(R["g"],rng)] if b else r
            for kind in range(3):
                tb=tables(s,f,kind,chk,R,Z,om); z,hv,pick,T=one(s,f,kind,chk,R,keys,tb,rng,ch); o[f"{chk}|{kind}|{f}"]=float(z)
                if keep: more[f"{chk}|{kind}|{f}"]=dict(halves=[float(x) for x in hv],T=T,over=float((R["A"].T@sp.csr_matrix(np.ones((len(r),1)))).shape[0]) and float((over(s)[R["i"],pick[R["own"]]]).mean()),places=np.bincount(pick[R["own"]],minlength=16)[:16].tolist())
                if kind==1:
                    for q,t in enumerate(fixed(s)):
                        S=sums(s.F[f],keys,1,t); x=np.arange(len(S))
                        for d,(E,N,Q,B) in enumerate(tb): o[f"{chk}|look{q+1}{'se'[d]}|{f}"]=float(E[x,S].sum()/np.sqrt(N[x,S].sum()+1e-9))
    return (o,more) if keep else o
# --- table-free check (V2)
def v2(s,Z,rng,n,firsts=None):
    L=s.L; w=[x["w"][0] if "U" not in x["why"][0] else None for x in L]; sig=ids([x[0] if x else f"?{i}" for i,x in enumerate(w)]) if firsts is None else firsts; wd=ids([x if x else f"?{i}" for i,x in enumerate(w)]); ln=s.use["odd"]; om=oddmat(s,Z,0); un=[s.pg,ids([x["side"] for x in L]),ids([x["s"] for x in L])]
    X=[E[:,:15] for E,_ in om]; P=[np.where(s.pg==p)[0] for p in range(s.pg.max()+1)]; nb=np.where(s.pg[1:]==s.pg[:-1])[0]; nb=nb[ln[nb]&ln[nb+1]]; out=np.zeros((n+1,12))
    def st(a):
        r=[]
        for lab in a:
            for u in un:
                for E in X:
                    g=np.unique(u*10000+lab,return_inverse=True)[1]; A=lambda q,m:(np.asarray(sp.csr_matrix((np.ones(len(g)),(q,np.arange(len(g)))),(m,len(g)))@E)**2).sum(); same=A(g,g.max()+1)-(E**2).sum(); q=nb[lab[nb]==lab[nb+1]]; r.append(same-2*(E[q]*E[q+1]).sum())
        return r
    for b in range(n+1):
        p=np.arange(len(L))
        if b:
            for x in P:
                t=x[~s.top[x]]
                if len(t)<3: continue
                adj=lambda q:(sig[q[x[1:]]]==sig[q[x[:-1]]]).sum(); c0=(sig[x[1:]]==sig[x[:-1]]).sum(); p[t]=rng.permutation(t); c=adj(p)
                for _ in range(200):
                    if c<=c0: break
                    i,j=rng.choice(t,2,False); p[i],p[j]=p[j],p[i]; k=adj(p)
                    if k>c: p[i],p[j]=p[j],p[i]
                    else: c=k
        out[b]=st([sig[p],wd[p]])
    return out
V2N=[f"V2|{l} {u}|{d}" for l in("sign","word") for u in("page","sheet side","sheet") for d in("start","end")]
# --- side: fixed tables with wrapping
def wrapside(s,Z,rng,n):
    A="abcdefghijklmnopqrstuvwxyz"; dec=dict(C="ch",S="sh",T="cth",K="ckh",P="cph",F="cfh"); strokes=dict(zip("aoeinrsdlyqkmtpfgcChSTKPF","2111122222234344422325566"[:25])); heb=lambda r:[1,2,3,4,5,6,7,8,9,10,20,30,40,50,60,70,80,90,100,200,300,400][min(r,21)]
    ev=lambda c,g:sum(g(A.index(x)) for x in dec.get(c,c)); T=[np.array(t) for t in([ev(c,lambda r:r+1) for c in s.sg],[k+1 for k in range(len(s.sg))],[int(strokes.get(c,3)) for c in s.sg],[ev(c,heb) for c in s.sg],[heb(k) for k in range(len(s.sg))])]; o=np.zeros((n+1,5*9*2*4)); q=0
    for f in range(4):
        R=s.rows(f,"odd"); om=oddmat(s,Z,f); i=R["i"]; PM=[R["r"][permg(R["g"],rng)] if b else R["r"] for b in range(n+1)]
        for t in T:
            S0=s.F[f]["C"]@t
            for m in range(4,13):
                for E,N in om:
                    for b,p in enumerate(PM): S=S0[p][R["own"]]; v=1+(S-1)%(s.n[i] if m==4 else m); o[b,q]=E[i,v].sum()/np.sqrt(N[i,v].sum()+1e-9)
                    q+=1
    return o
# --- side: do pointed-at words differ as a group? (tables learned by the fit check)
def feats(s):
    L=s.L; Y=[];I=[]; pw=Counter((x["p"],w) for x in L for w in x["w"])
    for i,x in enumerate(L):
        if not s.use["odd"][i]: continue
        for j in range(2,x["n"]-1):
            w=x["w"][j]
            if "U" not in x["why"][j]: I.append((i,j)); Y.append([len(w),pw[x["p"],w]>1,w==x["w"][j-1],w[-1]=="y",w[-1]=="n",w[-1] in "lr",w[0]=="q",w[0]=="o",bool(set(w)&set("ktpfTKPF")),"C" in w or "S" in w,"e" in w,"d" in w])
    I=np.array(I);Y=np.array(Y,float)
    for g in(s.pg[I[:,0]],s.n[I[:,0]]*20+I[:,1],s.pg[I[:,0]]): Y-=np.array([np.bincount(g,y)/np.maximum(np.bincount(g),1) for y in Y.T]).T[g]
    Y/=Y.std(0); X=np.zeros((len(L),W,Y.shape[1])); N=np.zeros((len(L),W)); X[I[:,0],I[:,1]+1]=Y; N[I[:,0],I[:,1]+1]=1; return X,N
def group(s,X,N,T,f,kind,rng,n):
    R=s.rows(f,"odd"); i=R["i"]; o=[]
    for b in range(n+1):
        k=R["r"][permg(R["g"],rng)] if b else R["r"]; c=[]
        for tr in(0,1): S=sums(s.F[f],k,kind,np.array(T[tr][1]))[R["own"]]; m=s.h[i]==tr; m1=~m; c.append([X[i[q],S[q]].sum(0)/np.sqrt(N[i[q],S[q]].sum()+1e-9) for q in(m,m1)])
        o.append(sum((x*y).sum() for x,y in c))
    o=np.array(o); return (o[0]-o[1:].mean())/o[1:].std(),(o>=o[0]).mean()
# --- planting
def shufZ(s,Z,rng):
    Z=Z.copy(); g=s.pg
    for j in range(14): i=np.where(~np.isnan(Z[:,j]))[0]; Z[i,j]=Z[i[permg(g[i],rng)],j]
    return Z
def truth(s,f,kind,wide,rng):
    """a made-up table whose sums spread over the line. wide: chance overshoot 8-25%, else 1-5%"""
    F=s.F[f]; r=s.rows(f,"fit"); V=over(s); fr=np.array([(F["C"][:,k]>0).mean() for k in range(len(s.sg))]); lo,hi=(.08,.25) if wide else (.01,.05)
    for _ in range(20000):
        if kind==0: t=rng.integers(1,13 if wide else 8,len(s.sg)+1)
        elif kind==1:
            c=np.where((fr>.02)&(fr<.7))[0] if f<3 or (fr<.7).sum()>6 else np.argsort(fr)[:12]; t=np.zeros(len(s.sg),int); k=rng.choice(c,min(5,len(c)),False); t[k]=rng.integers(1,11,len(k))
        else: t=np.where(rng.random(len(s.sg))<rng.uniform(.2,.8),rng.integers(1,int(rng.integers(2,10))+1,len(s.sg)),0); 
        if kind==2 and f==3: c=np.where(fr<.97)[0]; t=np.zeros(len(s.sg),int); k=rng.choice(c,int(rng.integers(3,9)),False); t[k]=rng.integers(1,int(rng.integers(2,7)),len(k))
        S=sums(F,r["r"],kind,t)[r["own"]]; ov=V[r["i"],S].mean(); h=np.bincount(S,minlength=W)/len(S)
        if lo<=ov<=hi and h[2:].max()<.4 and h[0]<(.5 if kind==1 else .12) and (f or h[1]<.12) and h.max()<.5: return t,ov
    return None,None
def plant(s,Z,f,kind,wide,d,rng,noise=0):
    """key words exchanged inside a page (D: section) until sums fit; oddness +d on the pointed-at word"""
    t,ov=truth(s,f,kind,wide,rng)
    if t is None: return None
    F=s.F[f]; nk=len(F["K"]); own=F["own"]; i=np.where(own>=0)[0]; row=own[i]; mn=np.full(nk,99); u=~np.array([s.L[a]["end"] and f==3 for a in i]); np.minimum.at(mn,row[u],s.n[i[u]]) if f<3 else None
    if f==3: mn=np.array([np.sort(s.n[i[(row==k)&u]])[0] if ((row==k)&u).any() else 99 for k in range(nk)])
    a=np.zeros(nk,int); a[row]=i; g=ids(zip(s.pg[a],s.top[a])) if f<3 else s.b[a]; k=permg(g,rng); S=sums(F,k,kind,t); 
    for g_ in(g,ids(zip(s.b[a],s.top[a])) if f<3 else g):
        for G in range(g_.max()+1):
            x=np.where(g_==G)[0]
            for y in x[S[x]>mn[x]]:
                c=x[(S[x]<=mn[y])&(S[y]<=mn[x])]
                if len(c): c=rng.choice(c); k[y],k[c]=k[c],k[y]; S[y],S[c]=S[c],S[y]
    B=s.b[a]; nogo=lambda S:((S==0)&(kind==2))|((S==1)&(f==0))
    for y in np.where((S>mn)|nogo(S))[0]:   # still no fit: take another key word of the section that fits
        c=np.where((B==B[y])&(S<=mn[y])&~nogo(S))[0]
        if len(c): c=rng.choice(c); k[y]=k[c]; S[y]=S[c]
    dr=int(rng.integers(2)); Z=Z.copy(); v=S[row]; j=v-1 if dr==0 else s.n[i]-v; ok=(v>0)&(j>=0)&(j<14); hit=np.where(ok)[0]; Z[i[hit],j[hit]]+=d
    if noise: m=rng.random(nk)<noise; q=np.where(m)[0]; k[q]=k[q[permg(g[q],rng)]]
    return Z,k,t,dr,ov
def pjob(a):
    ver,f,kind,wide,d,noise,seed=a; s,Z0=glob(ver); rng=np.random.default_rng(seed); r=plant(s,shufZ(s,Z0,rng),f,kind,wide,d,rng,noise)
    if r is None: return dict(a=a,none=1)
    Z,k,t,dr,ov=r; o=dict(a=a,chance_over=float(ov))
    for chk in("odd","fit"):
        R=s.rows(f,chk); keys=k[R["r"]]; tb=tables(s,f,kind,chk,R,Z)
        if chk=="fit" and d!=1.0: continue
        z,hv,pick,T=one(s,f,kind,chk,R,keys,tb,rng); true=sums(s.F[f],keys,kind,t); own=R["own"]; o[chk]=dict(z=float(z),halves=[float(x) for x in hv],same=float((pick==true)[own].mean()),over=float(over(s)[R["i"],true[own]].mean())); 
        tr=[tb[0 if chk=="fit" else dr][2][R["h"]==q,true[R["h"]==q]].sum() for q in(0,1)]; G=[]
        for q in(0,1): x=np.where(R["h"]==q)[0]; dd,tt=T[q]; G.append(float(tb[dd][2][x,sums(s.F[f],keys[x],kind,np.array(tt))].sum()))
        o[chk]["beat"]=[float(g-h) for g,h in zip(G,tr)]
    return o
def v2plant(a):
    u,d,seed=a; s,Z0=glob("ZL"); rng=np.random.default_rng(seed); Z=shufZ(s,Z0,rng); un=[s.pg,ids([x["side"] for x in s.L]),ids([x["s"] for x in s.L])][u]; tab=rng.integers(3,9,(un.max()+1,len(s.sg)+1)); i=np.where(s.F[0]["own"]>=0)[0]; v=tab[un[i],s.F[0]["first"][s.F[0]["own"][i]]]; ok=v<s.n[i]; i,v=i[ok],v[ok]; e=seed%2; j=np.where(e,s.n[i]-v,v-1); q=(j>1)&(j<14); Z[i[q],j[q]]+=d; o=v2(s,Z,rng,100); z=(o[0]-o[1:].mean(0))/o[1:].std(0); return dict(a=a,z=z.tolist())
GL={}
def glob(ver):
    if ver not in GL: L,Z=load(ver); GL[ver]=(Data(L),Z)
    return GL[ver]
def njob(a):   # null texts for the planted part: oddness shuffled, key words exchanged
    ver,seed=a; s,Z0=glob(ver); rng=np.random.default_rng(seed); return allcols(s,shufZ(s,Z0,rng),rng,1,sec=False)
def rjob(a):
    ver,b=a; s,Z=glob(ver); return b,allcols(s,Z,np.random.default_rng(10**6+b),b,keep=b==0)
def pool(n,fn,A,log,cs=1):
    from multiprocessing import Pool; import time; t=time.time(); o=[]
    with Pool(n) as P:
        for i,x in enumerate(P.imap_unordered(fn,A,cs)):
            o.append(x)
            if i%25==24: print(log,i+1,len(A),round(time.time()-t),"s",file=sys.stderr,flush=True)
    return o
if __name__=="__main__":
    M=sys.argv[1]; 
    if M=="info":
        s,Z=glob("ZL"); print(len(s.L),s.sg)
        for f in range(4):
            for c in("odd","fit","sec"): R=s.rows(f,c); print(FORMS[f],c,len(R["r"]),"keys",len(R["i"]),"lines",R["g"].max()+1,"groups; key words alone in their group",(np.bincount(R["g"])==1).sum())
        print("line lengths",np.bincount(s.n)); import time
        for a in [("ZL",f,k,w,1.0,0,5) for f in range(4) for k in range(3) for w in(0,1)]: t=time.time(); r=pjob(a); print(a,json.dumps(r)[:420],round(time.time()-t,1),flush=True)
        t=time.time(); njob(("ZL",1)); print("null text",time.time()-t); t=time.time(); print(v2plant((0,1.4,1))); print(time.time()-t)
    if M=="plant":
        n=int(sys.argv[2]); A=[("ZL",f,k,w,d,q,7000+1000*f+200*k+100*w+17*r) for f in range(4) for k in range(3) for w in(0,1) for d,q in((1.4,0),(1.0,0),(.4,0),(.14,0),(1.0,.2)) for r in range(10)]
        N=pool(n,njob,[("ZL",x) for x in range(200)],"null"); json.dump(N,open(O+"out_null.json","w")); P=pool(n,pjob,A,"plant"); V=pool(n,v2plant,[(u,d,50+r) for u in range(3) for d in(0,.4,1.0,1.4) for r in range(10)],"v2"); json.dump(dict(null=N,plant=P,v2=V),open(O+"out_plant.json","w"))
    if M=="real":
        ver=sys.argv[2]; n=int(sys.argv[3]); X=dict(pool(n,rjob,[(ver,b) for b in range(201)],ver)); s,Z=glob(ver); rng=np.random.default_rng(3); q=v2(s,Z,rng,300); w=wrapside(s,Z,rng,300); fx=feats(s); T=X[0][1]; G={f"{k}|{f}":group(s,*fx,T[f"fit|{k}|{f}"]["T"],f,k,rng,1000) for k in range(3) for f in range(4)}
        json.dump(dict(real=X[0][0],more=T,null=[X[b] for b in range(1,201)],v2=q.tolist(),wrap=w.tolist(),group=G,sg=s.sg),open(O+f"out_{ver}.json","w"),default=float)
