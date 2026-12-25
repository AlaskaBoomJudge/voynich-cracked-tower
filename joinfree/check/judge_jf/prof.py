from lib import *
import math,tempfile,time
P="PROJECT/recut/"
rd=lambda f:[x for l in open(f,encoding="utf-8") if (x:=l.split())]
T4=lambda n:rd(P+f"texts4/{n}~0~0.txt"); TX=lambda n:rd(P+f"texts/{n}.txt"); fl=lambda L:[w for x in L for w in x]
eights=lambda w:[w[i:i+8] for i in range(0,len(w),8)]
def like(w,L):
    o=[];i=0
    for x in L:
        if i>=len(w): break
        o.append(w[i:i+len(x)]); i+=len(x)
    return o
S=lambda L:[(i,w) for i,x in enumerate(L) for w in x]
def permute(L,seed,B,key):
    """words trade places only inside blocks of B words, same place in line, same key"""
    r=random.Random(seed); O=[list(x) for x in L]; st=0; ch=0
    while st<len(L):
        n=0; en=st
        while en<len(L) and n<B: n+=len(L[en]); en+=1
        g=collections.defaultdict(list)
        for i in range(st,en):
            for j,w in enumerate(L[i]): g[(0 if j==0 else 2 if j==len(L[i])-1 else 1,key(w))].append((i,j))
        for p in g.values():
            q=p[:]; r.shuffle(q)
            for (i,j),(a,b) in zip(p,q): O[i][j]=L[a][b]; ch+=L[a][b]!=L[i][j]
        st=en
    return O,ch/len(fl(L))
K1=lambda w:(w[:1],w[-1:],min(len(w),1)); K2=lambda w:(w[:2],w[-2:],min(len(w),2)); K0=lambda w:0
def sbook(L,k): return lines_(seam(S(L),k))
def profile(T,out,threads=3,nd=4,full=True):
    F=open(W+"/"+out,"a",encoding="utf-8")
    for n,L in T.items():
        d=tempfile.mkdtemp(dir=W); fs=[]; C={}
        def put(k,X): f=f"{d}/{k}.txt"; open(f,"w",encoding="utf-8",newline="\n").write("\n".join(" ".join(x) for x in X)); fs.append(f)
        put("b",L)
        for k in range(1,3): X,C["o",k]=permute(L,100+k,1000,K1); put(f"o{k}",X)
        for k in range(1,nd+1): X,C["t",k]=permute(L,200+k,1000,K2); put(f"t{k}",X)
        if full:
            for k in(1,2): put(f"s{k}",permute(L,300+k,500,K0)[0]); m=sbook(L,400+k); put(f"m{k}",m); put(f"n{k}",permute(m,500+k,500,K0)[0])
        R={}
        for l in subprocess.run([W+"/cost.exe",str(threads)]+fs,capture_output=True,text=True).stdout.split("\n"):
            q=l.split()
            if len(q)==3: R[q[0]]=float(q[2])
        shutil_rm(d); b=R["b"]
        d1=[(R[f"o{k}"]-b)/max(C["o",k],1e-9) for k in(1,2)]; d2=[(R[f"t{k}"]-b)/max(C["t",k],1e-9) for k in range(1,nd+1)]; s=S(L); c,kd=cov(s)
        o=f"{n:34s} {len(s):6d} w kinds {kd:5d} cover {c:2.0f}% bits {b:5.2f} | tie {tm(s)[0]:6.1f} | deep1 {np.mean(d1):6.3f} | deep2 {np.mean(d2):6.3f} ({min(d2):.3f} to {max(d2):.3f}; {100*C['t',1]:.0f}%)"
        if full: D=(R["s1"]+R["s2"])/2-b; m=(R["n1"]+R["n2"]-R["m1"]-R["m2"])/2; o+=f" | D {D:6.3f} seam share {100*m/D:4.0f}%"
        print(o,flush=True); F.write(o+"\n"); F.flush()
import shutil; shutil_rm=lambda d:shutil.rmtree(d,ignore_errors=True)
V=T4("Voynich_ZL_23"); r0=random.Random(1)
SRC={"egerton":"latin_herbarium_egerto","torrella":"latin_torrella_imagini","vienna4135":"Vienna_4135_Latin","dutch":"Brussels_3093-95_Dutch","german137":"F137_magic_German"}
src=lambda n:fl(T4(SRC[n]))[:21700]
IN="eioadlykCSr"
def base_forms(V,n,seed):
    """n different Voynich-like forms: the real ones by frequency (jittered among 8 neighbours), then invented ones made by one inner insertion"""
    r=random.Random(seed); ty=[w for w,_ in collections.Counter(fl(V)).most_common()]; b=[]
    for i in range(0,len(ty),8): x=ty[i:i+8]; r.shuffle(x); b+=x
    b=b[:n]; have=set(b); lg=[w for w in ty if len(w)>2]
    while len(b)<n:
        w=r.choice(lg); i=r.randrange(1,len(w)); z=w[:i]+r.choice(IN)+w[i:]
        if z not in have: have.add(z); b.append(z)
    return b
def strict(s,V,seed):
    ty=[w for w,_ in collections.Counter(s).most_common()]; m=dict(zip(ty,base_forms(V,len(ty),seed))); assert len(set(m.values()))==len(ty); return like([m[w] for w in s],V)
def twins(s,V,seed,wt):
    """every real word owns len(wt) forms (nobody else's), twins differ from the main form by one inner change and keep first and last sign"""
    r=random.Random(seed); ty=[w for w,_ in collections.Counter(s).most_common()]; b=base_forms(V,len(ty),seed); have=set(b); m={}
    for w,f in zip(ty,b):
        g=[f]; t=0
        while len(g)<len(wt) and len(f)>1 and t<200:
            t+=1; i=r.randrange(1,len(f)); k=r.random()
            z=f[:i]+r.choice("ei" if r.random()<.6 else IN)+f[i:] if k<.6 or len(f)<3 else (f[:i]+f[i+1:] if i<len(f)-1 else f) if k<.8 else (f[:i]+r.choice(IN)+f[i+1:] if i<len(f)-1 else f)
            if z not in have: have.add(z); g.append(z)
        m[w]=g
    o=[r.choices(m[w],wt[:len(m[w])])[0] for w in s]; back={z:w for w,g in m.items() for z in g}; assert [back[z] for z in o]==list(s); return like(o,V),m
