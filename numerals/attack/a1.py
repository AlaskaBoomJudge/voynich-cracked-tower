"""Attack 1: does any clerk-like code give common words AND weak word order? Fast grid (word order, tie not needed)."""
import sys; sys.path[:0]=["numerals","pixels"]
from part2 import *
def quick(P,K=4,seed=0):
    rng=np.random.default_rng(seed); W=flat(P); c=Counter(W); T=list(c); N=len(W); ix={w:i for i,w in enumerate(T)}; f=sorted(c.values(),reverse=True)
    pages=[[[ix[w] for w in l[0]] for l in L] for _,L in P]
    def m(pp): a=[x for L in pp for l in L for x in l[:-1]]; b=[x for L in pp for l in L for x in l[1:]]; return mi(np.array(a),np.array(b)),np.mean(np.array(a)==np.array(b))
    def sh():
        o=[]
        for L in pages:
            cl=[[0 if i==0 else 2 if i==len(l)-1 else 1 for i in range(len(l))] for l in L]; pool={}
            for k in(0,1,2): q=[x for l,c_ in zip(L,cl) for x,y in zip(l,c_) if y==k]; pool[k]=iter([q[i] for i in rng.permutation(len(q))])
            o.append([[next(pool[y]) for y in c_] for c_ in cl])
        return o
    t=m(pages); S=[m(sh()) for _ in range(K)]
    return dict(kinds=len(T)/N,top100=sum(f[:100])/N,top1=f[0]/N,once=sum(x==1 for x in f)/len(f),wo=t[0]-np.mean([s[0] for s in S]),dbl=t[1]/max(1e-9,np.mean([s[1] for s in S])))
def reuse(la,N,p,rng,hab=True):
    """book code: clerk re-uses a number he already wrote for this word (chance p, commoner ones likelier), else looks up any occurrence"""
    M,_=fit_message(book(KEY[la][0])[2000:][:N],book(KEY[la][1])); B=book(KEY[la][1]); pos=defaultdict(list); [pos[w].append(i+1) for i,w in enumerate(B)]; used=defaultdict(list); o=[]
    for w in M:
        x=used[w][rng.integers(len(used[w]))] if used[w] and rng.random()<p else pos[w][rng.integers(len(pos[w]))]
        used[w].append(x); o.append(x)
    return o
def nulls(o,N,share,kinds,rng):
    """empty numbers thrown in at random, from their own set, used unevenly (1/rank)"""
    z=1/np.arange(1,kinds+1); z/=z.sum(); base=10**6; r=[];i=0
    while len(r)<N:
        if rng.random()<share: r.append(base+int(rng.choice(kinds,p=z)))
        else: r.append(o[i]); i+=1
    return r
def hom(la,N,k,s,rng):
    """list; every word seen often has up to k numbers, used unevenly (1/rank^s)"""
    M=book(KEY[la][0])[2000:][:N]; c=Counter(M); H={}; n=0
    for w in sorted(c):
        q=min(k,max(1,int(np.ceil(c[w]/12)))); z=1/np.arange(1,q+1)**s; H[w]=(n,z/z.sum()); n+=q
    return [H[w][0]+1+int(rng.choice(len(H[w][1]),p=H[w][1])) for w in M]
def job1(a):
    name,fn=a; V=voy()["23"]; N=len(flat(V)); rng=np.random.default_rng(7); la,kind,*q=name
    if kind=="reuse": o=reuse(la,N,q[0],rng)
    if kind=="hom": o=hom(la,N,q[0],q[1],rng)
    if kind=="list+nulls": o=nulls(encode("a",la,[N])[0],N,q[0],q[1],rng)
    if kind=="reuse+nulls": o=nulls(reuse(la,N,q[0],rng),N,q[1],q[2],rng)
    if kind=="hom+nulls": o=nulls(hom(la,N,q[0],q[1],rng),N,q[2],q[3],rng)
    return name,quick(pour(V,o))
if __name__=="__main__":
    V=voy(); 
    for h in V: print("VOYNICH",h,{k:round(float(v),3) for k,v in quick(V[h]).items()})
    J=[]
    for la in KEY:
        J+=[(la,"reuse",p) for p in(.3,.5,.7,.8,.9,.95)]+[(la,"hom",k,s) for k in(4,8,20) for s in(1,2)]+[(la,"list+nulls",x,k) for x in(.25,.4,.5) for k in(100,1000)]+[(la,"reuse+nulls",p,x,300) for p in(.7,.85) for x in(.25,.4)]+[(la,"hom+nulls",8,1,x,300) for x in(.25,.4)]
    with Pool(4) as p:
        for n,r in p.imap(job1,[(j,0) for j in J]):
            ok=[.291/1.5>=0 and .212/1.5<=r["kinds"]<=.291*1.5,.471/1.5<=r["top100"]<=.489*1.5,r["wo"]<=.165*1.5]
            print(n,{k:round(float(v),3) for k,v in r.items()},"kinds/top100/order met:",ok,"<<< ALL" if all(ok) else "",flush=True)
