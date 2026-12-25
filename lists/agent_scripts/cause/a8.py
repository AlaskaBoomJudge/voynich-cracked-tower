"""learn the best alternating split of the words on half the leaves/pages, test on the other half; frames; examples; null rates"""
from lib import *
from a2f import start,end
import a6
from scipy.linalg import eigh
def learn(X,isodd,parity):
    cnt=collections.Counter(w for s in X for w in s.w); alph=[c for c,_ in collections.Counter(w[0] for s in X for w in s.w).most_common(20)];al2=[c for c,_ in collections.Counter(w[-1] for s in X for w in s.w).most_common(20)];b1=[c for c,_ in collections.Counter(w[:2] for s in X for w in s.w).most_common(30)];b2=[c for c,_ in collections.Counter(w[-2:] for s in X for w in s.w).most_common(30)];tw=[w for w,_ in cnt.most_common(40)]
    def fe(w): return np.array([w[0]==c for c in alph]+[w[-1]==c for c in al2]+[w[:2]==c for c in b1]+[w[-2:]==c for c in b2]+[w==t for t in tw]+[len(w)==k for k in range(1,9)]+[len(w)/5],float)
    F={w:fe(w) for w in cnt};D=len(next(iter(F.values())))
    C=np.zeros((2,7,D,D));
    for s in X:
        n=len(s.w);h=int(isodd(s));Y=np.array([F[w] for w in s.w]);Y=Y-Y.mean(0);C0=Y.T@Y
        C[h,0]+=C0/n*(n-1)
        for g in range(1,7):
            if n>g:
                q=Y[:-g].T@Y[g:]; C[h,g]+=(q+q.T)/2+(n-g)*C0/(n*(n-1))   # add back finite-line bias: expectation of each centred pair is -C0/(n(n-1))
    res=[];dirs=[]
    for h in(0,1):
        T=C[h,2]-C[h,1]+C[h,4]-C[h,3] if parity else C[h,2]
        w,V=eigh(T,C[h,0]+.01*np.trace(C[h,0])/D*np.eye(D)+5*np.eye(D));v=V[:,-1];dirs.append(v)
        c=C[1-h];tr=C[h];res.append(([v@tr[g]@v/(v@tr[0]@v) for g in range(1,7)],[v@c[g]@v/(v@c[0]@v) for g in range(1,7)]))
    return np.mean([r[0] for r in res],0),np.mean([r[1] for r in res],0),dirs,F,cnt
print("best alternating score of words, learned on one half, tested on the other: autocovariance by lag 1..6 over variance (x100). strict alternation = -,+,-,+,-,+")
for t,X in a6.comp():
    odd=(lambda s:leaf(s.page)%2) if t.startswith("Voy") else (lambda s:hash(str(s.page))%2)
    pid={p:i for i,p in enumerate(sorted({s.page for s in X},key=str))}
    if not t.startswith("Voy"): odd=lambda s:pid[s.page]%2
    for par in(True,False):
        tr,te,dirs,F,cnt=learn(X,odd,par); print(f"{t:32s} {'parity ' if par else 'lag 2  '} train {np.round(100*tr,1)} HELD-OUT {np.round(100*te,1)}",flush=True)
        if t in("Voynich ZL","name-number list"):
            v=dirs[1] if dirs[0]@dirs[1]>0 or True else 0; pr={w:F[w]@v for w in cnt}; W=[w for s in X for w in s.w]; med=np.median([pr[w] for w in W]);hi=[w for w in W if pr[w]>med];lo=[w for w in W if pr[w]<=med]
            f=lambda q:" ".join(f"{w}" for w,_ in collections.Counter(q).most_common(12)); m=min(len(hi),len(lo));rg=random.Random(1)
            print("     high side:",f(hi),"| types in",m,"words:",len(set(rg.sample(hi,m))));print("     low side: ",f(lo),"| types:",len(set(rg.sample(lo,m))))
# ------- null rates for Voynich line tail; pairs of pairs as covariance
print("\nLines: real against the same lines shuffled")
R=np.random.default_rng(3);X=voy()
def prep(X):
    for s in X:
        n=len(s.w);s.M=np.ones((n,n))
        for i in range(n):
            for j in range(i): s.M[i,j]=s.M[j,i]=like(s.w[i],s.w[j])
prep(X)
import copy
def shuf(X):
    o=[]
    for s in X: q=R.permutation(len(s.w));t=copy.copy(s);t.w=[s.w[i] for i in q];t.M=s.M[np.ix_(q,q)];o.append(t)
    return o
real=a6.lines_stats(X); a=np.array([x[1:] for x in real],float)
nl=np.mean([[(b[:,0]<=.05).mean(),(b[:,0]<=.01).mean(),(b[:,3]<=.05).mean(),(b[:,3]<=.01).mean()] for b in [np.array([x[1:] for x in a6.lines_stats(shuf(X))],float) for _ in range(8)]],0)
print("  parity top5/top1, two-apart top5/top1: real",np.round(100*np.array([(a[:,0]<=.05).mean(),(a[:,0]<=.01).mean(),(a[:,3]<=.05).mean(),(a[:,3]<=.01).mean()]),2),"shuffled",np.round(100*nl,2),"lines",len(a))
def quad(X):
    pg={};S=collections.defaultdict(float);C=collections.Counter()
    for s in X:
        n=len(s.w)
        if n<6: continue
        m=s.M.sum()-n;m/=n*(n-1);Q=s.M-m
        for i in range(n-3): S[s.page]+=Q[i,i+2]*Q[i+1,i+3];C[s.page]+=1
    k=list(C);return np.array([S[x] for x in k]),np.array([C[x] for x in k])
s,c=quad(X);z=[quad(shuf(X)) for _ in range(40)];sn=np.mean([x[0] for x in z],0);print("  pairs of pairs, covariance of A~A' with x~x' (x1000), real minus shuffled:",fm(bs(s-sn,c,scale=1000)),"shuffle sd",round(np.std([1000*x[0].sum()/c.sum() for x in z]),2))
U=[u for t,u in a6.comp() if t in("name-number list",)][0]; prep(U);s,c=quad(U);sn=np.mean([quad(shuf(U))[0] for _ in range(5)],0);print("     same, name-number list",fm(bs(s-sn,c,scale=1000)))
# ------ frames
A,pg=allpairs(X);d=A[:,2]-A[:,1]
print("\nA x A with the very same word: which A, which x (found; chance per line order in brackets, for A)")
fr=[(X[k].w[i],X[k].w[i+1],X[k].page,X[k].n) for k,i,j,_,_ in A[d==2] if X[k].w[i]==X[k].w[j]]
print("  frames",len(fr),"distinct A",len({f[0] for f in fr}),"distinct (A,x)",len({f[:2] for f in fr}));print("  A:",collections.Counter(f[0] for f in fr).most_common(20));print("  x:",collections.Counter(f[1] for f in fr).most_common(12));print("  frames seen more than once:",[(k,v) for k,v in collections.Counter(f[:2] for f in fr).most_common(12) if v>1])
pp=np.array([(lambda s,c:s.sum()/max(1,c.sum()))(*[x[p:p+1] for x in excess(A,simv(X,A),2)]) for p in range(len(pg))]);print("  pages above zero at lag 2:",(pp>0).sum(),"of",len(pp))
sh=[]
for _ in range(20):
    Y=shuf(X); v=np.array([Y[k].M[i,j] for k,i,j,_,_ in A]);s,c=excess(A,v,2);sh.append((s/np.maximum(c,1)>0).sum())
print("  same, shuffled lines:",np.mean(sh),"+-",np.std(sh))
# qo-middle neighbours
print("\nwords before / after a qo+tall word inside lines (share by start class; overall share)")
ov=collections.Counter(start(w) for s in X for w in s.w);b=collections.Counter();f=collections.Counter();be=collections.Counter();fe=collections.Counter();oe=collections.Counter(end(w) for s in X for w in s.w)
for s in X:
    for i in range(1,len(s.w)-1):
        if start(s.w[i])=="qo+tall": b[start(s.w[i-1])]+=1;f[start(s.w[i+1])]+=1;be[end(s.w[i-1])]+=1;fe[end(s.w[i+1])]+=1
for o,x,y in((ov,b,f),(oe,be,fe)): print("  "+" ".join(f"{k}:{x[k]/sum(x.values()):.2f}/{y[k]/sum(y.values()):.2f}({v/sum(o.values()):.2f})" for k,v in o.most_common(9)))
# ------ examples: strongest by z of the lag-2 sum among own reorderings
print("\nEXAMPLES")
ex=[]
for s in X:
    n=len(s.w)
    if n<7: continue
    prm=np.argsort(R.random((4000,n)),1);V=sum(s.M[prm[:,i],prm[:,i+2]] for i in range(n-2));o=sum(s.M[i,i+2] for i in range(n-2));ex.append(((o-V.mean())/(V.std()+1e-9),(V>=o-1e-9).mean(),100*(o-V.mean())/(n-2),s))
z=np.array([e[0] for e in ex]);print("  lines with 7+ inner words",len(ex),"; share above their own shuffled mean",(z>0).mean(),"; mean z",z.mean(),"sd",z.std(),"; z>2:",(z>2).mean(),"z>2.5",(z>2.5).sum())
nz=[]
for _ in range(1):
    for s in shuf(X):
        n=len(s.w)
        if n<7: continue
        prm=np.argsort(R.random((400,n)),1);V=sum(s.M[prm[:,i],prm[:,i+2]] for i in range(n-2));o=sum(s.M[i,i+2] for i in range(n-2));nz.append((o-V.mean())/(V.std()+1e-9))
nz=np.array(nz);print("  shuffled: >0",(nz>0).mean(),"z>2",(nz>2).mean(),"z>2.5",(nz>2.5).sum(),"mean",nz.mean())
for e in sorted(ex,key=lambda e:-e[0])[:16]:
    s=e[3];print(f"  {s.page}.{s.n} z {e[0]:.2f} p {e[1]:.4f} likeness +{e[2]:.0f} | full line: "+" ".join(w or "?" for w in s.full)+f" | inner stretch starts at word {s.st+2}: "+" ".join(s.w))
np.random.seed(0);print("  middling lines (z near the mean):")
for e in sorted(ex,key=lambda e:abs(e[0]-z.mean()))[:3]: s=e[3];print(f"  {s.page}.{s.n} z {e[0]:.2f} "+" ".join(s.w))
