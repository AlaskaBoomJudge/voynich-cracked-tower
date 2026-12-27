"""Own test for long wheels. A line of text is one point (its middle word). Two tests:
 W  inside pages, needs NO sheet order: wave power summed over sheets, against the same lines shuffled inside each page (page means, first-line and word-place-in-line habits taken out)
 C  beat kept across sheets: R1=|sum A|^2/sum|A|^2, R2=|sum A|^2 / middle value at nearby periods; against random sheet orders"""
from wbase import *; from concurrent.futures import ProcessPoolExecutor
PERW=(50,1e4); K=11
class Txt:
    def __init__(s,src):
        T=text(src); s.T=T; s.S=np.array([x[0] for x in T]); s.pg=np.array([x[0]*10+x[1] for x in T]); s.k=np.array([x[2] for x in T]); s.Y=np.array([val(x[5]) for x in T],float); c=np.zeros(len(T),int); u={}
        for i,x in enumerate(T): c[i]=u.setdefault(x[:3],len(u))
        s.L=c; nl=len(u); s.nl=nl; first=np.r_[0,np.where(np.diff(c))[0]+1]; s.len=np.bincount(c); s.ls=s.S[first]; s.lp=s.pg[first]; s.lk=s.k[first]
        s.pos=np.zeros((2,nl)); 
        for i in range(N):
            j=np.where(s.ls==i)[0]; s.pos[0,j]=np.cumsum(s.len[j])-s.len[j]/2; s.pos[1,j]=np.arange(len(j))+.5
        s.tot=np.array([np.bincount(s.ls,s.len,N),np.bincount(s.ls,minlength=N)],float)
        cls=[(0 if x[3]==0 else 2 if x[3]==x[4]-1 else 1)+3*(x[2]==0) for x in T]; g=grp[s.S]; s.hab=np.unique([f"{a}|{b}" for a,b in zip(g,cls)],return_inverse=True)[1]
    def lines(s,Y,mode):
        """line sums. mode page: habits and page mean out; sheet: only the overall mean out, plus a cube over sheet means taken out later"""
        Y=Y.copy(); ok=np.isfinite(Y); Z=np.where(ok,Y,0.)
        def out(Z,g): n=np.array([np.bincount(g,ok[:,k]) for k in range(Z.shape[1])]).T; m=np.array([np.bincount(g,Z[:,k]) for k in range(Z.shape[1])]).T/np.maximum(n,1); return np.where(ok,Z-m[g],0)
        if mode=="page": Z=out(Z,s.hab); Z=out(Z,s.pg)
        else: Z=out(Z,np.zeros(len(Z),int))
        Z/=np.sqrt((Z**2).sum(0)/ok.sum(0)); f=lambda A:np.array([np.bincount(s.L,A[:,k],s.nl) for k in range(A.shape[1])]).T
        return f(Z),f(ok*1.)
def freq(t,c): n=t.tot[c].sum(); r=t.tot[1].sum()/t.tot[0].sum() if c else 1; lo,hi=1/(PERW[1]*r),1/(PERW[0]*r); return np.arange(lo,hi,1/(2*n))
def FT(t,Z,c,f,perm=None):
    A=np.zeros((N,len(f),Z.shape[1]),np.complex64)
    for i in range(N): j=np.where(t.ls==i)[0]; e=np.exp(-2j*np.pi*np.outer(f,t.pos[c,j])).astype(np.complex64); z=Z[j].astype(np.float32); A[i]=e.real@z+1j*(e.imag@z)
    return A
def shuf(t,g):
    """lines shuffled inside pages: positions are made again from the new line lengths"""
    o=np.lexsort((g.random(t.nl),t.lp)); return o
class Fake: pass
def Wpow(t,Z,c,f,o=None):
    q=t
    if o is not None:
        q=Fake(); q.ls=t.ls; ln=t.len[o]; cs=np.cumsum(ln)-ln/2; st=np.array([cs[np.searchsorted(t.ls,i)]-ln[np.searchsorted(t.ls,i)]/2 for i in range(N)]); q.pos=np.array([cs-st[t.ls],t.pos[1]]); Z=Z[o]
    return (abs(FT(q,Z,c,f))**2).sum(0)
def Wjob(a): src,c,seed,n=a; t=Txt(src); Z,_=t.lines(t.Y,"page"); f=freq(t,c); g=np.random.default_rng([3,c,seed]); return np.array([Wpow(t,Z,c,f,shuf(t,g)) for _ in range(n)],np.float32)
def med(D,f):
    a=np.searchsorted(f,f/1.8); b=np.searchsorted(f,f*1.8); g=np.arange(0,len(f),8); M=np.array([np.median(D[a[i]:b[i]],0) for i in g]); return np.array([np.interp(f,f[g],M[:,j]) for j in range(D.shape[1])]).T
def coh(t,A,W,c,f,o,h=None):
    """A: sheets x f x K. cube over sheet means taken out along the order o"""
    m=A[2]; n=A[1]; F=A[0]; st=np.zeros(N); st[o]=np.cumsum(t.tot[c][o])-t.tot[c][o]; x=st+t.tot[c]/2; x=2*x/x.max()-1; V=np.vander(x,4); G=F.copy()
    B=np.array([V@np.linalg.lstsq(V*np.sqrt(n[:,[k]]),m[:,k]*np.sqrt(n[:,k]),rcond=None)[0] for k in range(m.shape[1])]).T   # smooth part per sheet
    G=F-W*B[:,None,:]; ph=np.exp(-2j*np.pi*np.outer(st,f)).astype(np.complex64)[:,:,None]; D=abs((G*ph).sum(0))**2; return D/((abs(G)**2).sum(0)+1e-9),D/med(D,f)
def sub(t,Y,c,f,keep):
    Y=Y.copy(); Y[~np.isin(t.k%2,keep)]=np.nan; Z,n=t.lines(Y,"sheet"); A=FT(t,Z,c,f); W=FT(t,n,c,f); q=lambda B:np.array([np.bincount(t.ls,B[:,k],N) for k in range(B.shape[1])]).T; nn=q(n); return (A,nn,q(Z)/np.maximum(nn,1)),W
def best(R,f): i,k=np.unravel_index(R.argmax(),R.shape); return float(R.max()),1/f[i],k
def plant(t,c,P,q,k,o,g,kind,gap=False):
    st=np.zeros(N); st[o]=np.cumsum(t.tot[c][o])-t.tot[c][o]
    if gap: e=np.zeros(N); e[g.choice(N,10,replace=False)]=g.random(10)*3000*(1 if c==0 else .117); st[o]+=np.cumsum(e)   # ten places where text we do not have was counted
    x=st[t.S]+(t.pos[1][t.L] if c else np.r_[0,np.cumsum(np.ones(len(t.S)))[:-1]]-np.r_[0,np.cumsum(t.tot[0])][t.S]); ph=(x/P+g.random())%1; y=t.Y[:,k].copy(); ok=np.isfinite(y); hit=(g.random(len(y))<q)&ok
    rk=abs(2*ph-1) if kind=="smooth" else (g.permutation(8)[(ph*8).astype(int)]+.5)/8
    for i in range(N): a=np.where((t.S==i)&ok)[0]; v=np.sort(y[a]); j=a[hit[a]]; y[j]=v[(rk[j]*len(v)).astype(int).clip(0,len(v)-1)]
    return y
def orders(src):
    t=text(src); return {k:np.argsort(place(prof(pairs(t,h))[0])) for k,h in (("all",(0,1)),(0,(0,)),(1,(1,)))}
def swap(o,g):
    o=o.copy(); i=0
    while i<N-1:
        if g.random()<.5: o[[i,i+1]]=o[[i+1,i]]; i+=2
        else: i+=1
    return o
def Cnull(t,A,W,c,f,g,n): return np.array([[best(R,f)[0] for R in coh(t,A,W,c,f,g.permutation(N))] for _ in range(n)])
def Creal(a):
    src,c,n=a; t=Txt(src); f=freq(t,c); O=orders(src); g=np.random.default_rng([4,c]); r=[]
    for lab,keep,o in (("even lines",(1,),O[0]),("odd lines",(0,),O[1]),("all lines, all-lines order",(0,1),O["all"])):
        A,W=sub(t,t.Y,c,f,keep); R=coh(t,A,W,c,f,o); z=Cnull(t,A,W,c,f,g,n); r.append((lab,[(best(R[w],f),(1+(z[:,w]>=R[w].max()).sum())/(n+1),np.quantile(z[:,w],.95)) for w in (0,1)],[float(x[np.argmin(abs(f*18.1-1)),8]) for x in R] if c else None))
    return a,r
SMP=[0,4,5,8,9]
def Pjob(a):
    """plants for C and W. marks reused from the real text"""
    c,P,q,kind,err,seed,mC,mW=a; t=Txt("ZL"); f=freq(t,c); O=orders_ZL; g=np.random.default_rng([8,c,P,int(q*100),len(kind),len(err),seed]); k=SMP[seed%5]; Y=t.Y.copy(); tr=O["all"]
    if err=="swaps": tr=swap(tr,g)
    Y[:,k]=plant(t,c,P,q,k,tr,g,kind,err=="gaps"); out=[]
    if err=="exact": Z,_=t.lines(Y,"page"); z=(Wpow(t,Z,c,f)-mW[0])/mW[1]; b=best(z,f); out.append(b[0]>=mW[2] and b[2]==k)
    else: out.append(np.nan)
    r=[]
    for h,keep in ((0,(1,)),(1,(0,))):
        A,W=sub(t,Y,c,f,keep); R=coh(t,A,W,c,f,O[h] if err=="half orders" else O["all"]); r.append([(best(R[w],f),mC[h][w]) for w in (0,1)])
    for w in (0,1): a_,b_=r[0][w],r[1][w]; out.append(a_[0][0]>=a_[1] and b_[0][0]>=b_[1] and a_[0][2]==b_[0][2]==k and abs(np.log(a_[0][1]/b_[0][1]))<np.log(1.1)); out.append((a_[0][0]>=a_[1] and a_[0][2]==k) or (b_[0][0]>=b_[1] and b_[0][2]==k))
    return a[:5],out
orders_ZL=orders("ZL")
if __name__=="__main__":
    pr=lambda *a:print(*a,flush=True); CL=["words","lines"]; mW={};mC={}
    with ProcessPoolExecutor(6) as ex:
        pr("== C, beat across sheets, best over all periods and 11 series; 500 random orders")
        for a,r in ex.map(Creal,[(s,c,500) for s in ("ZL","IT") for c in (0,1)]):
            if a[0]=="ZL": mC[a[1]]=[[r[h][1][w][2] for w in (0,1)] for h in (0,1)]
            for lab,x,e in r: pr(f"{a[0]} {CL[a[1]]:6s} {lab:27s}"+" | ".join(f"R{w+1} {b[0]:.1f} at {b[1]:.1f} {SER[b[2]]} p {p:.3f}" for w,(b,p,_) in enumerate(x))+(f" | ends l at 18.1 lines: {e[0]:.1f} {e[1]:.1f}" if e else ""))
        pr("== W, inside pages, all lines, no sheet order; 300 line shuffles")
        for s in ("ZL","IT"):
            for c in (0,1):
                t=Txt(s); f=freq(t,c); Z,_=t.lines(t.Y,"page"); S=Wpow(t,Z,c,f); z=np.concatenate(list(ex.map(Wjob,[(s,c,i,50) for i in range(6)]))); m,d=z.mean(0),z.std(0); q=((S-m)/d); mx=((z-m)/d).reshape(len(z),-1).max(1); b=best(q,f); 
                if s=="ZL": mW[c]=(m,d,np.quantile(mx,.95))
                top=[(SER[k],round(float(q[:,k].max()),1),round(float(1/f[q[:,k].argmax()]),1)) for k in np.argsort(-q.max(0))[:6]]; pr(f"{s} {CL[c]:6s} best z {b[0]:.1f} at {b[1]:.1f} {SER[b[2]]} p {(1+(mx>=b[0]).sum())/(len(mx)+1):.3f} (5% mark {np.quantile(mx,.95):.1f}); by series {top}")
        pr("== planted wheels, 20 per case on -y, ch/sh, k, -l, qo-. W | C R1 both halves, one half | C R2 both, one")
        J=[(c,P,q,kd,e,i,mC[c],mW[c]) for e in ("exact","half orders","swaps","gaps") for kd in ("smooth","jumbled") for c,Ps in ((0,(200,1000,5000)),(1,(24,120))) for P in Ps for q in (.1,.25,.5) for i in range(20)]; D=defaultdict(list)
        for a,o in ex.map(Pjob,J,chunksize=5):
            D[a].append(o)
            if len(D[a])==20: pr(f"{a[4]:12s}{a[3]:8s}{CL[a[0]]:6s} {a[1]:5d} {a[2]:.0%}",np.mean(np.array(D[a],float),0).round(2))
