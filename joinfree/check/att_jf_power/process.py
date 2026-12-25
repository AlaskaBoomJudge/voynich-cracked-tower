"""Rules: PROCESS_PROTOCOL.md"""
import sys; A=sys.argv[1:]; from jftexts import *
from slots import SL,rd as _rd
from multiprocessing import Pool
VF=[SL[k] for k in("tall sign","ch/sh","e count","i count","d inside","ending")]
RF=[lambda w:w[0],lambda w:w[-1],lambda w:min(9,len(w))//2,lambda w:min(4,sum(c in "aeiouy" for c in w)),lambda w:"s" in w,lambda w:"r" in w]
def edit2(a,b,c={}):
    """more than two changes apart"""
    if (a,b) in c: return c[a,b]
    if abs(len(a)-len(b))>2: c[a,b]=True; return True
    p=list(range(len(b)+1))
    for i,x in enumerate(a,1):
        q=[i]
        for j,y in enumerate(b,1): q.append(min(p[j]+1,q[-1]+1,p[j-1]+(x!=y)))
        p=q
    c[a,b]=p[-1]>2; return c[a,b]
class M:
    def __init__(s,L,F):
        s.L=L; s.W=fl(L); s.n=len(s.W); s.pos=np.array([0 if j==0 else 2 if j==len(x)-1 else 1 for x in L for j in range(len(x))]); s.ln=np.array([i for i,x in enumerate(L) for _ in x]); s.col=np.array([j for x in L for j in range(len(x))])
        s.g=(np.arange(s.n)//250)*3+s.pos; s.o0=np.lexsort((s.g,)); s.X=np.stack([np.unique([str(f(w)) for w in s.W],return_inverse=True)[1] for f in F]).astype(np.int16)
        u=np.unique(s.W,return_inverse=True); s.t=u[1]; T=list(u[0]); s.far=None; s.T=T
        st=np.cumsum([0]+[len(x) for x in L]); s.up=np.array([st[i-1]+j if i and j<len(L[i-1]) else -1 for i,x in enumerate(L) for j in range(len(x))])
        s.num=np.stack([[min(3,w.count(c)) for w in s.W] for c in "ei"])
    def shuf(s,r): q=np.lexsort((r.random(s.n),s.g)); p=np.arange(s.n); p[s.o0]=q; return p
    def stat(s,p):
        X=s.X; o={}; same=lambda a,b:X[:,p[a]]==X[:,p[b]]; n=s.n; I=np.arange(n)
        for k in(1,2,3):
            a=I[:-k][s.ln[:-k]==s.ln[k:]]; b=a+k; S=same(a,b); c=S.sum(0); o[f"m{k}"]=S.mean(); o[f"v{k}"]=c.var()
            f=np.array([edit2(s.W[i],s.W[j]) for i,j in zip(p[a],p[b])]); z=np.array([(S[i][f&((c-S[i])<=2)]).mean() for i in range(len(S))]); o[f"far{k}"]=z.mean()
            for q,nm in zip(s.num,"ei"): d=np.abs(q[p[a]]-q[p[b]]); d=d[d>0]; o[f"step_{nm}{k}"]=(d==1).mean() if len(d) else 0
        w=[];x=[]
        for k in(2,3,4):
            a=I[:-k]; b=a+k; mid=(s.pos[a]==1)&(s.pos[b]==1); same_l=s.ln[a]==s.ln[b]; nx=s.ln[b]-s.ln[a]==1
            w.append(same(a[mid&same_l],b[mid&same_l]).mean()); x.append(same(a[mid&nx],b[mid&nx]).mean() if (mid&nx).sum()>50 else np.nan)
        o["within"]=np.mean(w); o["across"]=np.nanmean(x)
        u=np.where(s.up>=0)[0]; o["above"]=same(u,s.up[u]).mean(); w=[]
        for k in range(8,13): a=I[:-k]; b=a+k; z=s.pos[a]==s.pos[b]; w.append(same(a[z],b[z]).mean())
        o["back8_12"]=np.mean(w); return o
def full(s,R=60,seed=5):
    r=np.random.default_rng(seed); t=s.stat(np.arange(s.n)); Z=[s.stat(s.shuf(r)) for _ in range(R)]; o={}
    for k in t: v=np.array([z[k] for z in Z]); o[k]=(100*(t[k]-v.mean()),(t[k]-v.mean())/max(v.std(),1e-9))
    e=np.mean([o[f"m{k}"][0] for k in(1,2,3)]); v=np.mean([o[f"v{k}"][0] for k in(1,2,3)]); o["bundle"]=(v/e if abs(e)>.15 else float("nan"),0)
    f=[np.mean([t[f"far{k}"] for k in(2,3)])]+[np.mean([z[f"far{k}"] for k in(2,3)]) for z in Z]; o["far23"]=(100*(f[0]-np.mean(f[1:])),(f[0]-np.mean(f[1:]))/np.std(f[1:])); o["mean13"]=(e,0); return o
# ---- rival makers
def maker(L,kind,beta,seed,tau=(3,5,4,4,6,3),B=500):
    """words of the same stretch, own joins; picks weigh join times likeness to the settings / the recalled word / the word above"""
    r=np.random.default_rng(seed); O=[]; i=0; q=collections.Counter(); ca=collections.Counter(); cb=collections.Counter()
    for x in L:
        for a,b in zip(x,x[1:]): q[a[-2:],b[:2]]+=1; ca[a[-2:]]+=1; cb[b[:2]]+=1
    N=sum(ca.values()); pm=lambda a,b:(q[a,b]+.5)/(ca[a]*cb[b]/N+.5) if a in ca else 1.
    hist=[]; st=None
    while i<len(L):
        j=i;n=0
        while j<len(L) and n<B: n+=len(L[j]); j+=1
        X=L[i:j]; c=collections.Counter(w for x in X for w in x); ty=list(c); ct=np.array([c[w] for w in ty],float); FX=np.array([[str(f(w)) for f in VF] for w in ty]); s2=[w[:2] for w in ty]; us=sorted(set(s2)); ui=np.array([us.index(z) for z in s2]); ch=[np.unique(FX[:,f],return_counts=True) for f in range(6)]; mean=[]
        cf=collections.Counter(x[0] for x in X); fw=np.array([cf[w] for w in ty],float)+.02
        idf=np.array([(FX==FX[k]).mean(0) for k in range(0)]) if 0 else None
        bulk=np.array([[ (ct*(FX[:,f]==v)).sum()/ct.sum() for v in FX[:,f]] for f in range(6)]).T
        def draw(f): return FX[r.choice(len(ty),p=ct/ct.sum()),f]
        if st is None: st=[draw(f) for f in range(6)]
        for x in X:
            o=[]
            for k in range(len(x)):
                w=(fw if k==0 else ct*np.array([pm(o[-1][-2:],z) for z in us])[ui]).copy()
                if kind=="process":
                    for f in range(6):
                        if r.random()<1/tau[f]: st[f]=draw(f)
                    w*=np.exp(beta*(FX==np.array(st)).sum(1))
                elif kind=="memory" and hist:
                    m=hist[-min(len(hist),1+r.geometric(1/3)-1)]; w*=np.exp(beta*(FX==m).sum(1))
                elif kind=="above" and O and k<len(O[-1]): w*=np.exp(beta*(FX==np.array([str(f(O[-1][k])) for f in VF])).sum(1))
                z=ty[r.choice(len(ty),p=w/w.sum())]; o.append(z); hist.append(np.array([str(f(z)) for f in VF])); hist=hist[-20:]
            O.append(o)
        i=j
    return O
def m13(L,R=12):
    s=M(L,VF); r=np.random.default_rng(9); g=lambda p:np.mean([(s.X[:,p[a]]==s.X[:,p[a+k]]).mean() for k in(1,2,3) for a in[np.arange(s.n-k)[s.ln[:-k]==s.ln[k:]]]]); t=g(np.arange(s.n)); return 100*(t-np.mean([g(s.shuf(r)) for _ in range(R)]))
def tune(a):
    e,kind,seed=a; L=VO[e,"23"]; goal=m13(L); lo,hi=0.,3.
    for _ in range(7):
        b=(lo+hi)/2
        if m13(maker(L,kind,b,seed))<goal: lo=b
        else: hi=b
    b=(lo+hi)/2; X=maker(L,kind,b,seed+50); return (kind,e,seed,round(b,2)),X
def go(a): n,L,F=a; return n,full(M(L,VF if F=="V" else RF))
def show(n,o): print(f"{' '.join(map(str,n)):34s} mean1-3 {o['mean13'][0]:5.2f} | far 2-3 {o['far23'][0]:5.2f} (z {o['far23'][1]:5.1f}) | bundle {o['bundle'][0]:6.2f} | within {o['within'][0]:5.2f} across {o['across'][0]:5.2f} | above {o['above'][0]:5.2f} back8-12 {o['back8_12'][0]:5.2f} | steps e {o['step_e1'][0]:5.1f} {o['step_e2'][0]:5.1f} {o['step_e3'][0]:5.1f}  i {o['step_i1'][0]:5.1f} {o['step_i2'][0]:5.1f} {o['step_i3'][0]:5.1f}",flush=True)
if __name__=="__main__":
    with Pool(int(A[0]) if A else 5) as p:
        J=[]
        if "real" in A:
            for h in("23","1"):
                for e in("ZL","IT"): J.append((("VOYNICH",h,e),VO[e,h],"V"))
        for e in("ZL","IT"): J+=[(("no memory, page kept",e,k),lseam(VO[e,"23"],870+k),"V") for k in(1,2,3)]
        J+=[(("self-copying",i),TX(f"selfcopy_{i}"),"V") for i in(1,2)]+[(("naibbe",),TX("naibbe"),"V")]
        J+=[(("book",n),TX(f"{n}_clean"),"R") for n in("latin","german","spanish","italian")]+[(("book",n),T4(F[n]),"R") for n in("vienna4135","paris412","torrella")]
        for n,X in p.imap(tune,[(e,k,s) for k in("process","memory","above") for e in("ZL","IT") for s in(1,2,3)]): J.append((n,X,"V")); print("tuned",n,flush=True)
        for n,o in p.imap(go,J): show(n,o)
