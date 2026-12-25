"""C. Known facts, one figure each, for every text on the same layouts; unfitted and fitted generators."""
from lib import *
def H(c): p=np.array([x for x in c if x>0],float); p/=p.sum(); return -(p*np.log2(p)).sum()
def mi(a,b): return H(Counter(a).values())+H(Counter(b).values())-H(Counter(zip(a,b)).values())
def facts(W,h,K=20):
    t=Text(W,h); rng=np.random.default_rng(0); w=t.w; F={}; n=t.n; w0=np.array([x[0] for x in w]); w1=np.array([x[-1] for x in w]); c=Counter("".join(w)); s=np.cumsum(sorted(c.values(),reverse=True))/sum(c.values()); F["signs for 99%"]=int((s<.99).sum()+1)
    L=np.array([len(x) for x in w]); F["mean length"]=L.mean(); F["spread of length"]=L.std()
    bg=Counter((x[i],x[i+1]) for x in w for i in range(len(x)-1)); fi=Counter(); [fi.update({a:k}) for (a,b),k in bg.items()]; F["next sign, bits"]=H(bg.values())-H(fi.values())
    o=Counter()
    for x in w:
        for i in range(len(x)):
            for j in range(i+1,len(x)):
                if x[i]!=x[j]: o[x[i],x[j]]+=1
    tot=sum(o.values()); F["strict order %"]=100*sum(max(k,o.get((b,a),0)) if a<b or (b,a) not in o else 0 for (a,b),k in o.items())/max(tot,1)
    F["different words"]=len(t.kinds); F["100 commonest %"]=100*np.sort(t.cnt)[::-1][:100].sum()/n
    V=set(t.kinds); D=defaultdict(set)
    for k in V:
        for i in range(len(k)): D[k[:i]+"*"+k[i+1:]].add(k); D[k[:i]+k[i+1:]].add(k)
        D[k].add(k)
    F["look-alike kinds %"]=100*np.mean([any(len(D[q])>1 for q in [k]+[k[:i]+"*"+k[i+1:] for i in range(len(k))]+[k[:i]+k[i+1:] for i in range(len(k)) if k[:i]+k[i+1:] in V]) for k in V])
    ord0=np.arange(n); S=[shuf(t,t.line,rng) for _ in range(K)]; G=[shuf(t,t.page,rng) for _ in range(K)]; il=t.line[:-1]==t.line[1:]
    def pairs(q): x=t.id[q]; c=Counter(zip(x[:-1][il],x[1:][il])); return sum(k-1 for k in c.values())
    F["same pair again"]=pairs(ord0)/max(np.mean([pairs(q) for q in S]),.5)
    j=lambda q:mi(w1[q][:-1][il],w0[q][1:][il])
    F["join inside lines"]=j(ord0)-np.mean([j(q) for q in S]); e=np.flatnonzero(~il); f=lambda p:mi(w1[e],w0[e+1][p]); F["join over line ends"]=f(np.arange(len(e)))-np.mean([f(rng.permutation(len(e))) for _ in range(K)])
    st=np.r_[True,~il]; en=np.r_[~il,True]; F["line start habit"]=mi(w0,st)-np.mean([mi(w0[q],st) for q in S]); F["line end habit"]=mi(w1,en)-np.mean([mi(w1[q],en) for q in S])
    memo={}
    def near(a,b):
        if (a,b) not in memo:
            x,y=t.kinds[a],t.kinds[b]
            if len(x)>len(y): x,y=y,x
            i=0
            while i<len(x) and x[i]==y[i]: i+=1
            memo[a,b]=a!=b and len(y)>=3 and (x[i:]==y[i+1:] or len(x)==len(y) and x[i+1:]==y[i+1:])
        return memo[a,b]
    sp=t.page[:-1]==t.page[1:]
    def nn(q): x=t.id[q]; return sum(near(a,b) for a,b in zip(x[:-1][sp],x[1:][sp])),(x[:-1][sp]==x[1:][sp]).sum()
    r=np.array([nn(q) for q in [ord0]+G[:10]],float); F["near twins together"]=r[0,0]/max(r[1:,0].mean(),.5); F["doubled words"]=r[0,1]/max(r[1:,1].mean(),.5); F["doubled, per 1000"]=1000*r[0,1]/n
    # drift: sign-pair use of neighbouring pages against pages far apart
    P=t.page.max()+1; ix={k:i for i,(k,_) in enumerate(bg.most_common(60))}; M=np.zeros((P,60))
    for x,p in zip(w,t.page):
        for i in range(len(x)-1):
            if (x[i],x[i+1]) in ix: M[p,ix[x[i],x[i+1]]]+=1
    M=np.sqrt(M/np.maximum(M.sum(1,keepdims=True),1)); M-=M.mean(0); M/=np.maximum(np.linalg.norm(M,axis=1,keepdims=True),1e-9); C=M@M.T; d=np.abs(np.subtract.outer(range(P),range(P))); F["drift between pages"]=C[(d>=1)&(d<=2)].mean()-C[d>=8].mean()
    return F
# ---------- fitted
def fitted(h,seed,step=.35,free=.5,joinrule=False,start=False,page=0,order=True,top=0):
    """wheels with the scribe's own beginnings, middles, endings, as many places as they are used. Per word: keep the last word and turn one wheel (step), else a new word."""
    lay,W=LAY[h]; R=random.Random(seed); P=[parts(w) if len(w)>1 else (w,"","") for w in W]; wh=[[p[j] for p in P] for j in range(3)]
    if top: keep=[{x for x,_ in Counter(v).most_common(top)} for v in wh]; wh=[[x for x in v if x in k] for v,k in zip(wh,keep)]
    ring=[[x for x,_ in Counter(v).most_common(25)] for v in wh]; [R.shuffle(r) for r in ring]; pos=[{x:i for i,x in enumerate(r)} for r in ring]
    # middles go with length class, so that short words exist: a new word draws beginning, middle, ending by themselves
    J=defaultdict(Counter); i=0; u0=Counter(w[0] for w in W); u1=Counter(w[-1] for w in W); S0=Counter(); LL=[k for _,l in lay for k in l]
    for k in LL:
        S0[W[i][0]]+=1
        for a,b in zip(W[i:i+k-1],W[i+1:i+k]): J[a[-1]][b[0]]+=1
        i+=k
    n=len(W); out=[]; q=None; g=0
    def ok(w,prev):
        if prev is None: r=S0[w[0]]/len(LL)/(u0[w[0]]/n) if start else 1
        else: r=J[prev[-1]][w[0]]/max(sum(J[prev[-1]].values()),1)/(u0[w[0]]/n) if joinrule else 1
        return R.random()<min(1,(r+.05)/3)
    for _,l in lay:
        if page: sub=[R.choices(v,k=page) for v in wh]      # this page's wheels hold only some of the parts
        else: sub=wh
        for k in l:
            for c in range(k):
                prev=out[-1] if c else None
                for tr in range(40):
                    if q and R.random()<step:
                        z=list(q); j=R.randrange(3); a=z[j]
                        z[j]=ring[j][(pos[j][a]+1)%len(ring[j])] if order and a in pos[j] else R.choice(sub[j])
                    else: z=[R.choice(sub[j]) for j in range(3)]
                    w="".join(z)
                    if w and ((not joinrule and prev is not None) or (not start and prev is None) or ok(w,prev)): break
                q=z; out.append(w)
    return out
FACT=["signs for 99%","mean length","spread of length","next sign, bits","strict order %","different words","100 commonest %","look-alike kinds %","same pair again","join inside lines","join over line ends","line start habit","line end habit","near twins together","doubled words","drift between pages"]
PAGE=60
KN=dict(a=dict(),b=dict(joinrule=True),c=dict(joinrule=True,start=True),d=dict(joinrule=True,start=True,page=PAGE),e=dict(joinrule=True,start=True,page=PAGE,step=.1))
NAME=dict(a="fitted wheels",b=" + join rule",c=" + line-start rule",d=" + own wheels a page",e=" + 1 word in 10 a step on")
if __name__=="__main__":
    h=sys.argv[1]; best=eval(sys.argv[2]) if len(sys.argv)>2 else {}; pg=best.pop("page",60); [v.update(page=pg) for v in KN.values() if "page" in v]
    V={k:facts(LAY[k][1],k) for k in "123"}; lo={f:min(V[k][f] for k in V) for f in FACT}; hi={f:max(V[k][f] for k in V) for f in FACT}
    span={f:(lo[f]-.25*abs(lo[f]),hi[f]+.25*abs(hi[f])) for f in FACT}; span["strict order %"]=(lo["strict order %"]-5,100)  # a quarter would let anything through
    T={"VOYNICH, this scribe":LAY[h][1],**{k:v for k,v in yard(h).items() if k not in("Letter chain 2","Letter chain 3")},**{k:take(g()) for k,g in GEN.items()},**{NAME[k]:fitted(h,1,**{**best,**v}) for k,v in KN.items()}}
    print("span allowed:",{f:(round(a,3),round(b,3)) for f,(a,b) in span.items()}); print(" "*26+"  ".join(f[:11].rjust(11) for f in FACT)+"  matched")
    for n,W in T.items():
        F=facts(W,h); m=[span[f][0]<=F[f]<=span[f][1] for f in FACT]; print(f"{n:26s}"+"  ".join((f"{F[f]:.3f}" if abs(F[f])<10 else f"{F[f]:.0f}").rjust(10)+("*" if k else " ") for f,k in zip(FACT,m)),f" {sum(m)}/16  doubled/1000 {F['doubled, per 1000']:.1f}",flush=True)
