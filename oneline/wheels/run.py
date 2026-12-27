"""Test 3 of WHEEL_PROTOCOL.md: long wheels in the running text, sheets in the order of the spelling line.
Strength R(period, series) = |sum over sheets A_s e^(i phase of the sheet's start)|^2 / sum |A_s|^2 : near 1 when sheets do not share a beat, near the number of sheets when all do.
A cubic drift over the sheet averages is taken out, separately in every order tried. usage: run.py real | power"""
import sys,json; sys.path[:0]=["order"]
from lib import *
from concurrent.futures import ProcessPoolExecutor
UJ=json.load(open("oneline/sheets.json")); nS=len(UJ); SER=["has k","has t","has p","has f","ch not sh","ends y","ends n","ends r","ends l","starts qo","word length"]; nK=11
par=lambda n:re.match(r"f(\d+)([rv])",n).groups()
def pages(u,o):
    q=defaultdict(list); [q[par(n)].append(n) for n in u["pages"]]; a=str(u["fol"][0]); b=str(u["fol"][-1])
    k=[(a,"r"),(a,"v")]+([(b,"r"),(b,"v")] if b!=a else [])
    if o=="O" and b!=a: k=[(b,"v"),(a,"r"),(a,"v"),(b,"r")]
    r=sum((q[x] for x in k),[]); assert len(r)==len(u["pages"]); return r
def val(w):
    if "?" in w: return [np.nan]*nK
    c="C" in w; s="S" in w; h=lambda x:float(any(y in w for y in x))
    return [h("kK"),h("tT"),h("pP"),h("fF"),float(c) if c!=s else np.nan]+[float(w[-1]==x) for x in "ynrl"]+[float(w.startswith("qo")),float(len(w))]
# --- place from one half of the lines
def places(keep):
    C=[]
    for u in UJ:
        c=Counter()
        for n in u["pages"]:
            for i,(l,_,_) in enumerate(PG[n]):
                if i%2 in keep:
                    for w in l[1:-1]: c.update(w[j:j+2] for j in range(len(w)-1))
        C.append(c)
    V=sorted({x for c in C for x in c}); X=np.array([[c[x] for x in V] for c in C],float); X=np.sqrt(X/X.sum(1,keepdims=True)); g=np.array([u["g"] for u in UJ]); r=[]
    for i in range(nS):
        me=np.arange(nS)!=i; A=X[(g=="A-plants")&me].mean(0); d=X[(g=="B-bathing")&me].mean(0)-A; r.append((X[i]-A)@d/(d@d))
    return np.array(r)
PL={"all":places((0,1)),0:places((0,)),1:places((1,))}; ORD={k:np.argsort(v) for k,v in PL.items()}   # 0 = place from 1st,3rd.. lines
class Text:
    """blocks = lists of pages; per word: block, tick inside the block for each clock, half, values"""
    def __init__(s,blocks):
        s.nB=len(blocks); B=[];T=[];H=[];Y=[];G=[]; s.len=np.zeros((3,s.nB))
        for b,ps in enumerate(blocks):
            t=[0,0,-1]
            for pi,n in enumerate(ps):
                for i,(l,st,_) in enumerate(PG[n]):
                    if st or i==0: t[2]+=1
                    for w in l: B.append(b);G.append(pi);T.append(list(t));H.append(i%2);Y.append(val(w)); t[0]+=1
                    t[1]+=1
            s.len[:,b]=[t[0],t[1],t[2]+1]
        s.B=np.array(B);s.T=np.array(T,float);s.H=np.array(H);s.Y=np.array(Y);s.G=np.array(G)
F0=Text([pages(u,"F") for u in UJ]); NW=F0.len.sum(1); WP=[(50,1e4),(50*NW[1]/NW[0],1e4*NW[1]/NW[0]),(2.5,1e4*NW[2]/NW[0])]; CL=["words","lines","paragraphs"]
def freqs(c): lo,hi=1/WP[c][1],1/WP[c][0]; st=1/(2*NW[c]); return lo+st*np.arange(int((hi-lo)/st)+1)
MASK=[0]*4+[1]+[0]*6                                                    # ch/sh has its own missing words
def prep(X,c,h,Y):
    """Fourier sums per block. Y: words x columns (with nan). returns A (f,block,col), mask sums W (f,block,2), means, counts, per block"""
    ix=np.where(X.H==h)[0]; y=Y[ix].copy(); ok=np.isfinite(y); y=y-np.nanmean(y,0); y/=np.nanstd(y,0)+1e-12; y[~ok]=0; b=X.B[ix]; t=X.T[ix,c]; f=freqs(c); nB=X.nB; K=y.shape[1]; y=y.astype(np.float32)
    A=np.zeros((len(f),nB,K),np.complex64); W=np.zeros((len(f),nB,2),np.complex64); n=np.zeros((nB,K)); m=np.zeros((nB,K))
    for s in range(nB):
        j=b==s; e=np.exp(-2j*np.pi*np.outer(f,t[j])).astype(np.complex64); yj=y[j]; A[:,s]=e.real@yj+1j*(e.imag@yj); W[:,s]=e@ok[j][:,[0,4]].astype(np.float32); n[s]=ok[j].sum(0); m[s]=yj.sum(0)/np.maximum(n[s],1)
    return A,W,m,n
def background(D,f):
    """middle value of D over periods from 1/1.8 to 1.8 times this one: so that a wheel cannot hide in its own yardstick"""
    a=np.searchsorted(f,f/1.8); b=np.searchsorted(f,f*1.8); g=np.arange(0,len(f),4); return np.stack([np.interp(f,f[g],v) for v in np.stack([np.median(D[a[i]:b[i]],0) for i in g],1)],1)
def strength(P,ln,c,Q,full=False):
    """P: orders x blocks. Per order and 11-series book: best strength, period, series; [0] against its own sheets, [1] against the background of nearby periods"""
    A,W,m,n=Q; f=freqs(c); nO,nB=P.shape; K=m.shape[1]; nb=K//nK; mk=np.array(MASK*nb); L=ln[P]; st=np.cumsum(L,1)-L; off=np.zeros_like(st); np.put_along_axis(off,P,st,1); x=(off+ln/2)/ln.sum()*2-1
    V=np.stack([x**j for j in range(4)],2); H=np.einsum("osi,osj,sk->okij",V,V,n[:,[0,4]],optimize=True)[:,mk]; r=np.einsum("osi,sk->oki",V,n*m); co=np.linalg.solve(H+1e-9*np.eye(4),r[...,None])[...,0]
    c_=np.einsum("osj,okj->kos",V,co,optimize=True).astype(np.float32); D=np.zeros((len(f),nO,K),np.float32); co=co.astype(np.float32)
    for k in range(K): D[:,:,k]=((abs(A[:,:,k])**2).sum(1)[:,None]-2*(c_[k]@(A[:,:,k].conj()*W[:,:,mk[k]]).real.T).T+((c_[k]**2)@(abs(W[:,:,mk[k]])**2).T).T)
    G=background(D.mean(1),f).astype(np.float32); V=V.astype(np.float32); e=np.exp(-2j*np.pi*f[0]*off); d=np.exp(-2j*np.pi*(f[1]-f[0])*off); best=np.full((2,nO,nb),-1.); fi=np.zeros((2,nO,nb),int); ki=np.zeros((2,nO,nb),int); R0=[]
    for q in range(len(f)):
        e4=e.astype(np.complex64); S=e4@A[q]
        for j in range(4): S-=((e4*V[:,:,j])@W[q])[:,mk]*co[:,:,j]
        S=S.real**2+S.imag**2
        for w,R in enumerate((S/D[q],S/G[q])):
            R=R.reshape(nO,nb,nK); a=R.argmax(2); v=R.max(2); u=v>best[w]; best[w][u]=v[u]; fi[w][u]=q; ki[w][u]=a[u]
        e*=d
        if full: R0.append((S[0]/D[q][0],S[0]/G[q]))
    return best,1/f[fi],ki,np.array(R0)
def nulls(rng,n,o,sd=3): return np.array([rng.permutation(nS) for _ in range(n)]),np.array([np.asarray(o)[np.argsort(np.arange(nS)+rng.normal(0,sd,nS))] for _ in range(n)])
pv=lambda b,z:(1+(z>=b[None]).sum(0))/(1+len(z))
same=lambda a,b:abs(np.log(a/b))<=np.log(1.1)
def inside(X,c,h,Y,rng,n):
    """extra: do the four pages of one sheet share a beat, whatever the order of the sheets? null: pages shuffled inside sheets. z of each period, best over all"""
    pg=X.B*10+X.G; U=np.unique(pg); Z=type("Z",(),{})(); Z.B=np.searchsorted(U,pg); Z.nB=len(U); Z.H=X.H
    s0=U//10; ln=np.array([X.T[Z.B==i,c].max()-X.T[Z.B==i,c].min()+1 for i in range(len(U))]); mn=np.array([X.T[Z.B==i,c].min() for i in range(len(U))]); Z.T=X.T-0; Z.T[:,c]-=mn[Z.B]
    y=Y.copy()
    for s in range(nS): j=(X.B==s)&(X.H==h); y[j]-=np.nanmean(y[j],0) if j.any() else 0
    A,_,_,_=prep(Z,c,h,y); f=freqs(c); K=A.shape[2]; off=np.zeros((n+1,len(U)))
    for o in range(n+1):
        for s in range(nS):
            j=np.where(s0==s)[0]; p=j if o==0 else rng.permutation(j); off[o,p]=np.cumsum(ln[p])-ln[p]
    D=(abs(A)**2).sum(1); T=np.zeros((n+1,len(f),K),np.float32)
    for s in range(nS):
        j=np.where(s0==s)[0]; e=np.exp(-2j*np.pi*f[:,None,None]*off[None][:,:,j]); v=e@A[:,j]; T+=(abs(v)**2/D[:,None]).transpose(1,0,2).astype(np.float32)
    z=(T-T.mean(0))/(T.std(0)+1e-3); z=z.reshape(n+1,len(f),K//nK,nK).transpose(0,2,1,3).reshape(n+1,K//nK,-1); a=z.argmax(2); b=z.max(2); return pv(b[0],b[1:]),1/f[a[0]//nK],a[0]%nK
def show(o): p,q,k=o; return f"p {p:.3f} at {q:.0f} {SER[k]}" if q>=20 else f"p {p:.3f} at {q:.1f} {SER[k]}"
def realjob(a):
    kind,c=a; rng=np.random.default_rng([5,c,len(kind),ord(kind[0]),ord(kind[-1])]); out=[]; N=1000
    if kind=="inside": 
        r=[inside(F0,c,h,F0.Y,rng,N) for h in (1,0)]; return kind,c,[([(float(x[0][0]),float(x[1][0]),int(x[2][0])) for x in r],None,None,None)]
    today=kind=="today"
    if today:
        q=defaultdict(list); [q[int(par(n)[0])].append(n) for u in UJ for n in u["pages"]]; X=Text([sorted(q[k],key=lambda n:(par(n)[1],list(PG).index(n))) for k in sorted(q)])
    else: X=Text([pages(u,kind[0]) for u in UJ]) if kind[0]!="F" else F0
    PA=np.array([rng.permutation(X.nB) for _ in range(N)]); Q=[]
    for h in (1,0):
        o=np.arange(X.nB) if today else ORD[1-h]; o=o[::-1] if kind.endswith("back") else o; PB=np.array([o[np.argsort(np.arange(X.nB)+rng.normal(0,3,X.nB))] for _ in range(N)]); Q.append(strength(np.vstack([o[None],PA,PB]),X.len[c],c,prep(X,c,h,X.Y),True))
    f=freqs(c)
    for w in (0,1):
        res=[];loc=[];Z=[];top=[]
        for b,p,k,R in Q: b,p,k=b[w][:,0],p[w][:,0],k[w][:,0]; res.append((float(pv(b[0],b[1:N+1])),float(p[0]),int(k[0]))); loc.append(float(pv(b[0],b[N+1:]))); Z.append((b[:N+1],p[:N+1],k[:N+1])); top.append((float(b[0]),float(np.quantile(b[1:N+1],.95))))
        P=[np.array([(z[0][1:]>=v).mean() for v in z[0]]) for z in Z]; fp=float(np.mean((P[0][1:]<=.05)&(P[1][1:]<=.05)&same(Z[0][1][1:],Z[1][1][1:])&(Z[0][2][1:]==Z[1][2][1:])))
        jt=np.minimum(Q[0][3][:,w],Q[1][3][:,w]); i,k=np.unravel_index(jt.argmax(),jt.shape); out.append((res,loc,top,(fp,float(jt.max()),float(1/f[i]),int(k))))
    return kind,c,out
def plant(rng,c,P,q,truth,k):
    """fraction q of the words take the value the wheel shows; values are dealt from the same sheet's own words, so the shares stay about the same"""
    y=F0.Y[:,k].copy(); st=np.zeros(nS); st[truth]=np.cumsum(F0.len[c][truth])-F0.len[c][truth]; t=st[F0.B]+F0.T[:,c]; u=abs(((t/P+rng.random())%1)*2-1); hit=(rng.random(len(y))<q)&np.isfinite(y)
    for s in range(nS): a=np.where(F0.B==s)[0]; v=np.sort(y[a][np.isfinite(y[a])]); j=a[hit[a]]; y[j]=v[np.minimum((u[j]*len(v)).astype(int),len(v)-1)]
    return y
PER=[(200,1000,5000),(24,120,600),(4,21,107)]
def swap(rng,o):
    o=o.copy(); i=0
    while i<nS-1:
        if rng.random()<.5: o[i],o[i+1]=o[i+1],o[i]; i+=2
        else: i+=1
    return o
def powjob(a):
    c,P,q,err=a; rng=np.random.default_rng([9,c,int(P),int(q*100),len(err)]); nb=33; N=200; full=ORD["all"]; ks=np.arange(nb)%nK; Ys=[]
    for b in range(nb):
        tr={"exact":full,"half orders":full,"neighbors swapped":swap(rng,full),"sheets random":rng.permutation(nS)}[err]; Y=F0.Y.copy(); Y[:,ks[b]]=plant(rng,c,P,q,tr,ks[b]); Ys.append(Y)
    r=[]; PA,_=nulls(rng,N,full); Y=np.hstack(Ys)
    for h in (1,0):
        if err=="sheets random":
            z=[inside(F0,c,h,np.hstack(Ys[i:i+3]),rng,N) for i in range(0,nb,3)]; p,t,k=(np.concatenate(x) for x in zip(*z)); r.append((np.stack([p,p]),np.stack([t,t]),np.stack([k,k]))); continue
        o=ORD[1-h] if err=="half orders" else full; A,W,m,n=prep(F0,c,h,Y); z=[]
        for i in range(0,nb,3): j=slice(i*nK,(i+3)*nK); b,t,k,_=strength(np.vstack([o[None],PA]),F0.len[c],c,(A[:,:,j],W,m[:,j],n[:,j])); z.append((np.stack([pv(b[w][0],b[w][1:]) for w in (0,1)]),t[:,0],k[:,0]))
        r.append(tuple(np.concatenate(x,1) for x in zip(*z)))
    out=[]
    for w in (0,1):
        (p1,t1,k1),(p2,t2,k2)=[[x[w] for x in q] for q in r]; g1=(p1<=.05)&(k1==ks)   # any period counts: a narrow wheel can win at half or a third of its period
        v=g1&(p2<=.05)&(k2==ks)&same(t1,t2); out+=[v.mean(),g1.mean()]
    return a,out,[v[ks==k].mean() for k in range(nK)]
if __name__=="__main__":
    if sys.argv[1]=="real":
        print("place from odd lines against place from even lines: rank r %.3f; sheets moved by"%np.corrcoef(np.argsort(ORD[0]),np.argsort(ORD[1]))[0,1],np.bincount(abs(np.argsort(ORD[0])-np.argsort(ORD[1]))).tolist(),"(0,1,2.. places)"); print("words, lines, paragraphs:",NW,"periods tried:",[len(freqs(c)) for c in range(3)],"longest/shortest",[(round(a,1),round(b)) for a,b in WP])
        J=[(k,c) for c in range(3) for k in ("F","O","F back","O back","today","inside")]
        with ProcessPoolExecutor(6) as ex:
            for kind,c,O in ex.map(realjob,J):
              for w,(r,loc,top,jt) in enumerate(O):
                m=r[0][2]==r[1][2] and bool(same(r[0][1],r[1][1])); ps=max(r[0][0],r[1][0])<=.05
                print(f"{CL[c]:10s} {kind:7s} {"" if loc is None else "strength "+"12"[w]} | even lines {show(r[0])} | odd lines {show(r[1])} | same {m} PASS {m and ps}"+("" if loc is None else f" | against near-neighbor shuffles p {loc[0]:.3f} {loc[1]:.3f} | strength {top[0][0]:.1f} (5% mark {top[0][1]:.1f}), {top[1][0]:.1f} ({top[1][1]:.1f}) | false passes in random orders {jt[0]:.3f} | best shared: {jt[1]:.1f} at {jt[2]:.1f} {SER[jt[3]]}"),flush=True)
    else:
        J=[(c,P,q,e) for e in ("exact","neighbors swapped","half orders","sheets random") for c in range(3) for P in PER[c] for q in (.05,.1,.25)+((.5,) if e in ("neighbors swapped","half orders") else ())]; print("share of 33 planted books (3 per series) that pass in both halves; by series for strength 2:",[x for x in SER],flush=True)
        with ProcessPoolExecutor(6) as ex:
            for a,o,k in ex.map(powjob,J): print(f"{a[3]:18s} {CL[a[0]]:10s} period {a[1]:5d} causes {a[2]:.0%}: strength 1 {o[0]:.2f} (even lines alone {o[1]:.2f}) | strength 2 {o[2]:.2f} ({o[3]:.2f}) | {np.round(k,2).tolist()}",flush=True)
