import sys; sys.path[:0]=["numerals","pixels"]
from slots import *; from part1 import roman,book,rd
from multiprocessing import Pool
from bisect import bisect_left
import os
def voy():
    from dig import sel
    return {h:[(n,[(list(l[0]),l[1],l[2]) for l in L]) for n,L in sel(h)] for h in("1","23")}
flat=lambda P:[w for _,L in P for l in L for w in l[0]]
def pour(P,src):
    o=[];i=0
    for n,L in P:
        q=[]
        for l in L:
            r=src[i:i+len(l[0])]; i+=len(l[0])
            if r: q.append((r,l[1],l[2]))
        if q: o.append((n,q))
    return o
# ---------- codes
KEY={"latin":("latin_herbarium_egerton747","latin_platearius_practica"),"castilian":("castilian_chirino_espejo_menor_dano_medicina","castilian_sevillana_medicina")}
CODES="a b c1 c2 c3 c4 d1 d2 e1 e2 f1 f2 f3".split()
def fit_message(M,B):
    S=sorted(set(B)); s=set(S); cache={}
    def near(w):
        if w in s: return w
        if w not in cache:
            i=bisect_left(S,w); lcp=lambda x:len(os.path.commonprefix([x,w])); cache[w]=max(S[max(0,i-1):i+1],key=lcp)
        return cache[w]
    return [near(w) for w in M],np.mean([w in s for w in M])
def encode(code,lang,sizes,seed=0,p=1.0):
    """numbers (one per written word) for a text of the given page sizes; second value: the plain unit behind each number"""
    rng=np.random.default_rng(seed); N=sum(sizes); M=book(KEY[lang][0])[2000:]; B=book(KEY[lang][1]); 
    if code[0] in "bcd": M2,_=fit_message(M[:N],B)
    if code=="a": d={}; return [d.setdefault(w,len(d)+1) for w in M[:N]],M[:N]
    if code=="b": W=sorted(set(M[:N])|set(B)); v=np.cumsum(rng.integers(1,4,len(W))); d=dict(zip(W,map(int,v))); return [d[w] for w in M[:N]],M[:N]
    if code[0]=="f":
        c=Counter(M[:N]); W=sorted(c); L=[w for w in W for _ in range(int(min(3,np.ceil(c[w]/150)) if code=="f3" else np.ceil(c[w]/12)))]; n=np.arange(1,len(L)+1)
        if code in("f1","f3"): n=rng.permutation(n)
        d=defaultdict(list); [d[w].append(int(x)) for w,x in zip(L,n)]; return [d[w][rng.integers(len(d[w]))] for w in M[:N]],M[:N]
    if code[0]=="e": T=list("".join(M))[:N]; B=[w[0] for w in B[:5000 if code=="e2" else 1000]]; s=set(B); T=[x if x in s else "e" for x in T]
    else: T=M2
    pos=defaultdict(list); [pos[w].append(i) for i,w in enumerate(B)]
    def nearest(l,q): i=bisect_left(l,q); return min(l[max(0,i-1):i+1],key=lambda x:abs(x-q))
    o=[];last=len(B)//2; pg=np.repeat(np.arange(len(sizes)),sizes)
    for i,w in enumerate(T):
        l=pos[w]; ran=l[rng.integers(len(l))]
        if code in("c2","e2"): x=nearest(l,last) if rng.random()<p else ran
        elif code=="c3": x=nearest(l,int((pg[i]+.5)/len(sizes)*len(B))) if rng.random()<p else ran
        elif code=="c4": x=l[0]
        else: x=ran
        last=x; o.append(x+1)
    if code=="d1": o=[y for x in o for y in((x-1)//320+1,(x-1)%320//8+1,(x-1)%8+1)][:N]; T=[t for t in T for _ in range(3)][:N]
    if code=="d2": o=[y for x in o for y in((x-1)//320+1,(x-1)%320+1)][:N]; T=[t for t in T for _ in range(2)][:N]
    return o,T
def voynote(m,top):
    """compact Voynich notation: commonest digit forms of the fitted slots until there are enough different numbers"""
    from itertools import product
    order=[sorted(d,key=d.get,reverse=True) for d in m.forms]; n=[min(2,len(o)) for o in order]
    def words(): return ["".join(x) for x in product(*[o[:k] for o,k in zip(order,n)])]
    while 1:
        W=[w for w in dict.fromkeys(words()) if w]
        if len(W)>=top: return W
        c=[(m.forms[k][order[k][n[k]]]/m.forms[k][order[k][0]] if n[k]<len(order[k]) else -1) for k in range(m.K)]; n[int(np.argmax(c))]+=1
# ---------- facts
def lev1(a,b):
    if a==b or abs(len(a)-len(b))>1: return False
    if len(a)>len(b): a,b=b,a
    i=0
    while i<len(a) and a[i]==b[i]: i+=1
    return a[i+1:]==b[i+1:] if len(a)==len(b) else a[i:]==b[i+1:]
def twins(T):
    d=defaultdict(set)
    for w in T:
        for i in range(len(w)): d[(w[:i]+"*"+w[i+1:])].add(w)
    T=set(T); return np.mean([any(len(d[w[:i]+"*"+w[i+1:]])>1 for i in range(len(w))) or any(w[:i]+w[i+1:] in T for i in range(len(w))) or any(len(d.get(w[:i]+"*"+w[i:],()))>0 for i in range(len(w)+1)) for w in T])
def facts(P,seed=0,K=8):
    rng=np.random.default_rng(seed); W=flat(P); c=Counter(W); T=list(c); N=len(W); r={}
    cc=Counter()
    for w in T:
        for i in range(len(w)):
            for j in range(i+1,len(w)):
                if w[i]!=w[j]: cc[w[i],w[j]]+=1
    r["order"]=sum(max(cc[a,b],cc[b,a]) for a,b in cc if a<b or (b,a) not in cc)/max(1,sum(cc.values()))
    s=Counter("".join(W)); z=np.cumsum(sorted(s.values(),reverse=True))/sum(s.values()); r["signs"]=int(np.searchsorted(z,.99)+1)
    r["twins"]=twins(T); r["len"]=np.mean([len(w) for w in W]); r["lensd"]=np.std([len(w) for w in W]); r["lenT"]=np.mean([len(w) for w in T])
    r["kinds"]=len(T)/N; f=sorted(c.values(),reverse=True); r["top100"]=sum(f[:100])/N; r["top1"]=f[0]/N; r["once"]=sum(x==1 for x in f)/len(f)
    idx={w:i for i,w in enumerate(T)}; pages=[[[idx[w] for w in l[0]] for l in L] for _,L in P]
    first=np.array([hash(w[0])%997 for w in T]); lst=np.array([hash(w[-1])%997 for w in T])
    def m(pages):
        a=[];b=[];oa=[];ob=[]
        st=[];fi=[];en=[];la=[]
        for L in pages:
            for i,l in enumerate(L):
                a+=l[:-1]; b+=l[1:]
                if i and L[i-1] and l: oa.append(L[i-1][-1]); ob.append(l[0])
                if len(l)>2: st+=[1]+[0]*(len(l)-1); fi+=l; en+=[0]*(len(l)-1)+[1]
        a=np.array(a);b=np.array(b);oa=np.array(oa);ob=np.array(ob);fi=np.array(fi)
        return dict(wo=mi(a,b),tie=mi(lst[a],first[b]),over=mi(lst[oa],first[ob]),ls=mi(np.array(st),first[fi]),le=mi(np.array(en),lst[fi]),dbl=np.mean(a==b),look=np.mean([tw(x,y) for x,y in zip(a,b)]),pr=rep(a,b))
    memo={}
    def tw(x,y):
        k=(x,y) if x<y else (y,x)
        if k not in memo: memo[k]=lev1(T[x],T[y])
        return memo[k]
    def rep(a,b): q=np.bincount(np.unique(a*len(T)+b,return_counts=True)[1]); return sum(n*k*(k-1)/2 for k,n in enumerate(q))
    def shuf():
        o=[]
        for L in pages:
            cl=[[0 if i==0 else 2 if i==len(l)-1 else 1 for i in range(len(l))] for l in L]; pool={}
            for k in(0,1,2): q=[x for l,c in zip(L,cl) for x,y in zip(l,c) if y==k]; pool[k]=iter([q[i] for i in rng.permutation(len(q))])
            o.append([[next(pool[y]) for y in c] for c in cl])
        return o
    def shuf0():
        o=[]
        for L in pages:
            q=rng.permutation([x for l in L for x in l]); i=0; R=[]
            for l in L: R.append(list(q[i:i+len(l)])); i+=len(l)
            o.append(R)
        return o
    t=m(pages); S=[m(shuf()) for _ in range(K)]
    S0=[m(shuf0()) for _ in range(K)]
    for k in("ls","le"): r[k]=t[k]-np.mean([q[k] for q in S0])
    for k in("wo","tie","over"): r[k]=t[k]-np.mean([s[k] for s in S])
    for k in("dbl","look","pr"): r[k]=t[k]/max(1e-9,np.mean([s[k] for s in S]))
    r["dbl%"]=100*t["dbl"]; r["look%"]=100*t["look"]
    # page-to-page spelling: sign shares per page, as root shares; difference by distance
    A={x:i for i,x in enumerate(s)}; F=np.zeros((len(P),len(A)))
    def prof(pg): 
        F=np.zeros((len(pg),len(A)))
        for i,L in enumerate(pg):
            for l in L:
                for x in l:
                    for ch in T[x]: F[i,A[ch]]+=1
        return np.sqrt(F/F.sum(1,keepdims=True))
    G=prof(pages); D=((G[:,None]-G[None])**2).sum(2); n=len(D); off=lambda D,a,b:np.mean([D[i,j] for i in range(n) for j in range(i+a,min(n,i+b+1))])
    q=rng.permutation(N); i=0; R=[]
    allw=[x for L in pages for l in L for x in l]
    for L in pages: k=sum(map(len,L)); R.append([[allw[j] for j in q[i:i+k]]]); i+=k
    G0=prof(R); D0=((G0[:,None]-G0[None])**2).sum(2); r["pgdiff"]=off(D,1,n)/off(D0,1,n); r["fade"]=(off(D,min(20,n//2),n)-off(D,1,1))/off(D0,1,n)
    return r
def kappa(x,ok,lag):
    a=x[:-lag];b=x[lag:];g=ok[:-lag]&ok[lag:]; p=np.bincount(x[ok])/ok.sum(); ch=(p**2).sum(); return (np.mean(a[g]==b[g])-ch)/(1-ch) if ch<.98 else 0.
LAGS=(1,5,20,100)
def slow(P,seed=0,model=None,starts=2):
    rng=np.random.default_rng(seed); W=flat(P); T=list(dict.fromkeys(W)); c=Counter(W)
    if model is None:
        t=[T[i] for i in rng.permutation(len(T))][:2000]; model=Slots(t).best(rng,(4,5,6,7),starts)
    vt={w:model.viterbi(w) for w in T}; ok=np.array([vt[w] is not None for w in W]); pg=np.repeat(np.arange(len(P)),[sum(len(l[0]) for l in L) for _,L in P]); out=[]
    for k in range(model.K):
        x=np.array([model.ids[vt[w][k]] if vt[w] else 0 for w in W]); xx=np.unique(x,return_inverse=True)[1]; h=mi(xx[ok],xx[ok])
        if h<.15: continue
        g=(mi(xx[ok],pg[ok])-np.mean([mi(rng.permutation(xx[ok]),pg[ok]) for _ in range(3)]))/h
        out.append([kappa(xx,ok,l) for l in LAGS]+[g,h])
    # blind to slots
    fe=[]; al=np.ones(len(W),bool)
    sg=[s for s,n in Counter("".join(W)).most_common(20)]
    for n,fn in [("has "+s,lambda w,s=s:int(s in w)) for s in sg]+[("first",lambda w:ord(w[0])),("last",lambda w:ord(w[-1])),("first two",lambda w:hash(w[:2])),("length",len)]:
        x=np.unique([fn(w) for w in W],return_inverse=True)[1]
        if np.bincount(x).max()<.97*len(x): fe.append((kappa(x,al,1),n,[round(float(kappa(x,al,l)),3) for l in LAGS[1:]]))
    fe.sort(reverse=True); return dict(cover=ok.mean(),slots=out,feat=fe[:2],forms=[len(f) for f in model.forms])
def ssum(s):
    k=np.array(s["slots"]); m=k[:,0]; return k[np.argmax(m)],np.median(m),k[:,4].max()
def render(o,note,m):
    if note=="roman": return [roman(x,"med") for x in o]
    W=voynote(m,max(o)); return [W[x-1] for x in o]
_M=None
def model():
    V=voy(); c=Counter(w for w in flat(V["23"]) if "?" not in w); return Slots([w for w in c if c[w]>1]).best(np.random.default_rng(1),(5,6,7),3)
def job(a):
    name,P=a; return name,facts(P),slow(P),len(flat(P))
if __name__=="__main__":
    import pickle
    V=voy(); L=V["23"]; sizes=[sum(len(l[0]) for l in q) for _,q in L]; m=model(); print("notation slots",[len(f) for f in m.forms]); J=[]
    for la in [k for k in KEY if k in sys.argv]:
        M=book(KEY[la][0])[2000:]; print(la,"message words found in key",round(fit_message(M[:sum(sizes)],book(KEY[la][1]))[1],3)); J.append((f"{la} plain",pour(L,M[:sum(sizes)])))
        for c in CODES:
            o,_=encode(c,la,sizes)
            for note in("roman","voynote"): J.append((f"{la[:3]} {c} {note} max {max(o)}",pour(L,render(o,note,m))))
    from make import join
    for n,f in () if "other" not in sys.argv else (("self-copying","selfcopy_1"),("join-only look-alike","seam_ZL_23_1"),("Naibbe","naibbe")): J.append((n,pour(L,[join(w) for w in rd(f"recut/texts/{f}.txt")])))
    if "voynich" in sys.argv: J=[("Voynich 1",V["1"]),("Voynich 2+3",V["23"]),("Voynich 2+3, only words with ?-free",[(n,[([w for w in l[0] if "?" not in w],l[1],l[2]) for l in q if [w for w in l[0] if "?" not in w]]) for n,q in L])]
    R=[]
    with Pool(4) as p:
        for x in p.imap(job,J): R.append(x); print(x[0],{k:round(float(v),3) for k,v in x[1].items()},"\n    slots",x[2]["forms"],"cover",round(x[2]["cover"],2)," | ".join(",".join(f"{v:.2f}" for v in s[:5]) for s in x[2]["slots"]),"feat",[(round(a,2),b) for a,b,_ in x[2]["feat"]],flush=True)
    pickle.dump(R,open("numerals/part2_%s.pkl"%("_".join(sys.argv[1:])),"wb"))
