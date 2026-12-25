"""Layouts, yardsticks, generators and the three main tests. Run from the ASTRA folder with PYTHONPATH=pixels;kabbalah/tables"""
import sys,re,random,itertools,numpy as np
from collections import Counter,defaultdict
from dig import sel,join,parts,meta
def layout(h):
    """list of (folio number, line lengths) and the words"""
    L=[];W=[]
    for n,P in sel(h): L.append((int(re.match(r"f(\d+)",n)[1]),[len(l[0]) for l in P])); W+=[w for l in P for w in l[0]]
    return L,W
LAY={h:layout(h) for h in "123"}
class Text:
    def __init__(s,words,h):
        s.lay=LAY[h][0]; n=len(LAY[h][1]); words=list(words); assert len(words)>=n,(len(words),n); s.w=words[:n]; s.n=n
        s.line=np.repeat(np.arange(sum(len(l) for _,l in s.lay)),[k for _,l in s.lay for k in l]); s.page=np.repeat(np.arange(len(s.lay)),[sum(l) for _,l in s.lay])
        s.odd=np.repeat([f%2 for f,_ in s.lay],[sum(l) for _,l in s.lay]).astype(bool)
        s.kinds,s.id=np.unique(np.array(s.w,object).astype(str),return_inverse=True); s.cnt=np.bincount(s.id)
        s.len=np.array([len(k) for k in s.kinds]); m=max(s.len.max(),2); A=sorted({c for k in s.kinds for c in k}); ix={c:i+1 for i,c in enumerate(A)}
        s.ch=np.zeros((len(s.kinds),m),int);
        for i,k in enumerate(s.kinds): s.ch[i,:len(k)]=[ix[c] for c in k]
        key={}; s.ana=np.array([key.setdefault("".join(sorted(k)),len(key)) for k in s.kinds])
def shuf(t,unit,rng): return np.lexsort((rng.random(t.n),unit))   # positions, shuffled inside unit
# ---- 1 anagrams
def ana_counts(t,o,lags=(1,2,3)):
    x=t.id[o]; r=[]
    for d in lags:
        a,b=x[:-d],x[d:]; m=(t.page[:-d]==t.page[d:])&(a!=b)&(t.len[a]==t.len[b])&(t.len[a]>=3); a,b=a[m],b[m]
        an=t.ana[a]==t.ana[b]; h2=(t.ch[a]!=t.ch[b]).sum(1)==2; r.append((an.sum(),(h2&~an).sum()))
    return np.array(r)
def anagrams(t,rng,K=200):
    o=np.arange(t.n); v=ana_counts(t,o); N={}
    for u,name in((t.line,"line"),(t.page,"page")): N[name]=np.array([ana_counts(t,shuf(t,u,rng)) for _ in range(K)])
    P=N["page"]; tot,ctl=v[:,0].sum(),v[:,1].sum(); p=P.sum(1); l=N["line"].sum(1)
    c=t.cnt/t.n; g=defaultdict(float); g2=defaultdict(float)
    for i,k in enumerate(t.kinds):
        if t.len[i]>=3: g[t.ana[i]]+=c[i]; g2[t.ana[i]]+=c[i]**2
    pairs=sum(((t.page[:-d]==t.page[d:]).sum()) for d in(1,2,3)); chance=pairs*sum(g[k]**2-g2[k] for k in g)
    rich=sum(t.cnt[i] for i in range(len(t.kinds)) if t.len[i]>=3 and np.sum((t.ana==t.ana[i]))>1)/t.cnt[t.len>=3].sum()
    f=lambda x,q:(x-q.mean())/max(q.std(),1)
    return dict(n=int(tot),chance=chance,page=p[:,0].mean(),z=f(tot,p[:,0]),line=l[:,0].mean(),zl=f(tot,l[:,0]),ratio=(tot+1)/(p[:,0].mean()+1),ctl=(ctl+1)/(p[:,1].mean()+1),rich=rich)
# ---- 2 steps in a cyclic order
PL=("first","second","last but one","last","beginning","middle","ending")
def slots(t):
    """codes 0..9 for the ten commonest values, -1 otherwise"""
    F=[lambda w:w[0],lambda w:w[1:2] or "-",lambda w:w[-2:-1] or "-",lambda w:w[-1],lambda w:parts(w)[0],lambda w:parts(w)[1] or "-",lambda w:parts(w)[2]]; R=[];Full=[];N=[]
    for f in F:
        v=[f(k) for k in t.kinds]; c=Counter()
        for x,n in zip(v,t.cnt): c[x]+=n
        top=[x for x,_ in c.most_common(10)]; ix={x:i for i,x in enumerate(top)}; al={x:i for i,x in enumerate(c)}
        R.append(np.array([ix.get(x,-1) for x in v])); Full.append(np.array([al[x] for x in v])); N.append(top)
    return R,Full,N
def mats(t,S,o):
    x=t.id[o]; R,Full,_=S; out=[]
    for d in(1,2,3):
        same=t.page[:-d]==t.page[d:]; od=t.odd[:-d]
        for q in range(7+3*(d==1)):
            j=q if q<7 else q-3; a,b=R[j][x[:-d]],R[j][x[d:]]; m=same&(a>=0)&(b>=0)&(a!=b)
            if q>=7:
                for i in{4,5,6}-{j}: m=m&(Full[i][x[:-d]]==Full[i][x[d:]])
            out.append([np.bincount(a[m&f]*10+b[m&f],minlength=100).reshape(10,10) for f in(od,~od)])
    return np.array(out,np.float32)   # 24 x 2 x 10 x 10
LOOK=[(d,PL[q] if q<7 else "clean "+PL[q-3]) for d in(1,2,3) for q in range(7+3*(d==1))]
def best_cycles(D):
    """exact best cyclic order for each antisymmetric gain matrix (B,10,10); returns successor array"""
    B,K,_=D.shape; M=1<<(K-1); dp=np.full((M,B,K-1),-1e9,np.float32); bp=np.zeros((M,B,K-1),np.int8); E=D[:,1:,1:]
    for j in range(K-1): dp[1<<j,:,j]=D[:,0,j+1]
    for m in range(1,M):
        if m&(m-1)==0: continue
        J=[j for j in range(K-1) if m>>j&1]
        for j in J:
            pr=[i for i in J if i!=j]; c=dp[m^(1<<j)][:,pr]+E[:,pr,j]; k=c.argmax(1); dp[m,:,j]=c[np.arange(B),k]; bp[m,:,j]=np.array(pr)[k]
    last=(dp[M-1]+D[:,1:,0]).argmax(1); suc=np.zeros((B,K),int); r=np.arange(B); suc[r,last+1]=0; m=np.full(B,M-1)
    for _ in range(K-2): p=bp[m,r,last].astype(int); suc[r,p+1]=last+1; m=m^(1<<last); last=p
    suc[r,0]=last+1; return suc
def steps(t,rng,K=100):
    S=slots(t); X=np.array([mats(t,S,np.arange(t.n) if k==0 else shuf(t,t.line,rng)) for k in range(K+1)])  # K+1,24,2,10,10
    tr=X.reshape(-1,10,10); te=X[:,:,::-1].reshape(-1,10,10); D=tr-tr.transpose(0,2,1); s=best_cycles(D); r=np.arange(len(tr))[:,None]; a=np.arange(10)[None]
    f=(te[r,a,s]-te[r,s,a]).sum(1).reshape(K+1,24,2).sum(2); mv=te.sum((1,2)).reshape(K+1,24,2).sum(2); sc=f/np.maximum(mv,1); z=(f[0]-f[1:].mean(0))/np.maximum(f[1:].std(0),1)
    sp=((te[r,a,s]>te[r,s,a]).mean(1)).reshape(K+1,24,2)[0].mean(1); i=int(z.argmax()); orders=[[S[2][LOOK[i][1] and (PL.index(LOOK[i][1].replace("clean ","")))]],s.reshape(K+1,24,2,10)[0,i]]
    return dict(z=z,share=sc[0],zmax=z[i],where=LOOK[i],eff=sc[0,i],spread=sp[i],spreads=sp,moves=int(mv[0,i]),orders=orders)
# ---- 3 evenness
def evenness(t,rng,K=100):
    b=Counter();e=Counter();c=Counter()
    for k,n in zip(t.kinds,t.cnt):
        if len(k)<2: continue
        p=parts(k); q=(p[0],p[1]+p[2]); b[q[0]]+=n; e[q[1]]+=n; c[q]+=n
    B=[x for x,_ in b.most_common(10)]; E=[x for x,_ in e.most_common(10)]; M=np.array([[c[x,y] for y in E] for x in B],float)
    M=M[M.sum(1)>0][:,M.sum(0)>0] if M.sum() else M; Q=M.sum(1,keepdims=True)*M.sum(0,keepdims=True)/max(M.sum(),1); ok=(Q>0)&(Q>=1); df=max((M.shape[0]-1)*(M.shape[1]-1),1); chi=((M-Q)**2/np.maximum(Q,1e-9))[ok].sum()/df
    def rep(o):
        x=t.id[o]; return sum(((x[:-d]==x[d:])&(t.page[:-d]==t.page[d:])).sum() for d in range(1,11))
    def back(o):
        x=t.id[o]; return ((x[:-2]==x[2:])&(x[1:-1]!=x[2:])&(t.page[:-2]==t.page[2:])).sum()
    o=np.arange(t.n); r=np.array([rep(shuf(t,t.page,rng)) for _ in range(K)]); g=np.array([back(shuf(t,t.line,rng)) for _ in range(K)]); R,G=rep(o),back(o)
    return dict(chi=chi,cells=M.sum()/t.n,rep=(R+1)/(r.mean()+1),zrep=(R-r.mean())/max(r.std(),1),back=(G+1)/(g.mean()+1),zback=(G-g.mean())/max(g.std(),1))
def run(words,h,seed=0):
    t=Text(words,h); rng=np.random.default_rng(seed); return anagrams(t,rng),steps(t,rng),evenness(t,rng)
def row(name,r):
    a,s,e=r; return (f"{name:26s}| ana {a['n']:5d} freq {a['chance']:6.0f} page {a['page']:6.0f} z {a['z']:6.1f} line {a['line']:6.0f} z {a['zl']:6.1f} ratio {a['ratio']:5.2f} ctl {a['ctl']:5.2f} rich {100*a['rich']:3.0f}% | step z {s['zmax']:6.1f} {100*s['eff']:5.1f}% of {s['moves']:5d} spread {10*s['spread']:4.1f} lag {s['where'][0]} {s['where'][1]:16s}| chi/df {e['chi']:7.2f} ({100*e['cells']:2.0f}%) rep {e['rep']:5.2f} z {e['zrep']:6.1f} back {e['back']:5.2f} z {e['zback']:5.1f}")
# ---- letter chain
def chain(h,seed,k=3,n=None):
    """trained on one scribe; looks back k signs, across spaces; restarts at each line start; words cut to the same line lengths"""
    lay,W=LAY[h]; R=random.Random(seed); T=defaultdict(Counter); i=0; LL=[x for _,l in lay for x in l]
    for m in LL:
        s="^"+" ".join(W[i:i+m])+" "; i+=m
        for j in range(1,len(s)): T[s[max(0,j-k):j]][s[j]]+=1
    T={c:(list(v),list(itertools.accumulate(v.values()))) for c,v in T.items()}; out=[]
    for m in LL:
        s="^"; g=0
        while g<m:
            c=T.get(s[-k:]) or T["^"]; x=R.choices(c[0],cum_weights=c[1])[0]
            if x==" " and s[-1] in " ^": continue
            s+=x; g+=x==" "
        out+=s[1:].split()
    return out
def rd(f): return [w for l in open(f,encoding="utf8") for w in l.split()]
def yard(h):
    Y={n:rd(f"recut/texts/{n.lower()}_clean.txt") for n in("Latin","German","Italian","Spanish")}
    Y["Self-citation"]=[join(w) for w in rd("data/raw/rt2026/data__controls__selfcitation__selfcite_seed1.txt")]; Y["Naibbe"]=[join(w) for w in rd("recut/texts/naibbe.txt")]
    for s in(1,2,3): Y[f"Letter chain {s}"]=chain(h,s)
    return Y
# ---- generators, unfitted: 15 letters, 5 vowels
CO="bcdfghjklmnprst"; VO="aeiou"; N=13000
def take(g): return list(itertools.islice(g,N))
def g1():  # all pairs, row k joins each letter with the one k further on (22 -> here 20 signs)
    A=CO+VO
    while 1:
        for k in range(1,20):
            for i in range(20): yield A[i]+A[(i+k)%20]
def g2():  # each gate with all 25 vowel pairs
    while 1:
        for k in range(1,15):
            for i in range(15):
                for v in VO:
                    for u in VO: yield CO[i]+v+CO[(i+k)%15]+u
def rot(w):  # reported order: each letter heads the row in turn, the rest treated the same way
    if len(w)<2: yield w; return
    for i in range(len(w)): r=w[i:]+w[:i]; yield from (r[0]+x for x in rot(r[1:]))
def g3(seed=1):
    R=random.Random(seed)
    while 1: yield from rot("".join(R.sample(CO+VO,R.choice((3,4,5)))))
def g4(seed=1):  # running letter x vowel x name letter x vowel, then the same turned round
    R=random.Random(seed)
    while 1:
        nm=R.sample(CO,4)
        for x in CO:
            for y in nm:
                for v in VO:
                    for u in VO: yield x+v+y+u
                for v in VO:
                    for u in VO: yield y+v+x+u
def g5():  # Llull: 84 triples, 20 rooms each, in the order of the Ars Magna
    R="bcdt bctb bctc bctd bdtb bdtc bdtd btbc btbd btcd cdtb cdtc cdtd ctbc ctbd ctcd dtbc dtbd dtcd tbcd".split()
    while 1:
        for a,b,c in itertools.combinations("bcdefghik",3):
            for r in R: yield "".join({"b":a,"c":b,"d":c,"t":"t"}[x] for x in r)
def ringparts(R,n,k):
    s=set()
    while len(s)<n: s.add("".join(R.choice(CO if i%2==0 else VO) for i in range(R.choice(k))))
    s=list(s); R.shuffle(s); return s
def g6(seed=1):  # like a counter: inner wheel turns a notch a word
    R=random.Random(seed); a,b,c=ringparts(R,15,(1,2)),ringparts(R,12,(1,2)),ringparts(R,10,(1,2))
    while 1:
        for x in a:
            for y in b:
                for z in c: yield x+y+z
def g7(seed=1):  # all three turn together; after a round the inner ones are shifted
    R=random.Random(seed); a,b,c=ringparts(R,15,(1,2)),ringparts(R,15,(1,2)),ringparts(R,15,(1,2))
    while 1:
        for k in range(15):
            for j in range(15):
                for i in range(15): yield a[i]+b[(i+j)%15]+c[(i+k)%15]
def g8(seed=1,swap=.15,new=.1):  # meditative
    R=random.Random(seed); w=list("bade")
    while 1:
        yield "".join(w); r=R.random()
        if r<new: w=[R.choice(CO if i%2==0 else VO) for i in range(R.choice((3,4,5,6)))]
        elif r<new+swap: i,j=R.sample(range(len(w)),2); w[i],w[j]=w[j],w[i]
        else: i=R.randrange(len(w)); A=CO if w[i] in CO else VO; w[i]=A[(A.index(w[i])+1)%len(A)]
GEN={"G1 gates":g1,"G2 gates + vowels":g2,"G3 name permutations":g3,"G4 name and running letter":g4,"G5 Llull table":g5,"G6 wheels, counter":g6,"G7 wheels, together":g7,"G8 meditative":g8}
