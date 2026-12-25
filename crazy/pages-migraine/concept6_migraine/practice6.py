from c6 import *
import time
fo=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),f"practice_{sys.argv[1]}.txt"),"w",encoding="utf8")
def say(s): print(s,flush=True); fo.write(s+"\n"); fo.flush()
V=[p for p in pages("ZL") if p["hand"] in "123" and sum(len(l[0]) for l in p["lines"])>=40]
T=os.path.join(R,"recut","texts"); rd=lambda f:[w for l in open(f"{T}/{f}.txt",encoding="utf8") for w in l.split()]
def shuf(rng):
    o=[]
    for p in V:
        L=list(p["lines"]); m=[i for i,l in enumerate(L) if not l[1] and not l[2]]; q=rng.permutation(m)
        L2=list(L)
        for a,b in zip(m,q): L2[a]=L[b]
        o.append(dict(p,lines=[(list(l[0]),l[1],l[2]) for l in L2]))
    return o
def near(P,seed=0):
    rng=np.random.default_rng(seed); a=b=0
    for p in P:
        S=[set(l[0]) for l in p["lines"]]; n=len(S)
        if n<8: continue
        M=np.array([[len(x&y) for y in S] for x in S],float); i=np.arange(n)
        for d in (1,2,3): a+=M[i[:-d],i[d:]].sum(); b+=(M.sum()-np.trace(M))/(n*(n-1))*(n-d)
    return a/b
def tweak(w,rng):
    i=rng.integers(len(w)); return w[:i]+"oeadykl"[rng.integers(7)]+w[i+1:] if rng.random()<.5 or len(w)<2 else w[:i]+w[i+1:]
def nearcopy(rng,p0,tw=.0):
    P=shuf(rng)
    for p in P:
        L=p["lines"]
        for i in range(1,len(L)):
            src=[w for l in L[max(0,i-3):i] for w in l[0]]
            for j in range(len(L[i][0])):
                if rng.random()<p0: x=src[rng.integers(len(src))]; L[i][0][j]=tweak(x,rng) if rng.random()<tw else x
    return P
def attack(P,rng,peak,mode):
    if mode=="lines":
        A=[]
        for p in P:
            n=len(p["lines"]); a=np.zeros(n)
            if rng.random()<.4: c=rng.uniform(0,n); a=np.exp(-.5*((np.arange(n)-c)/2.5)**2)
            A.append(a)
    else:
        n=P[-1]["idx"]+1; a=np.zeros(n); c=rng.uniform(0,12)
        while c<n: a=np.maximum(a,np.exp(-.5*((np.arange(n)-c)/1.5)**2)); c+=rng.uniform(9,18)
        A=[np.full(len(p["lines"]),a[p["idx"]]) for p in P]
    for p,a in zip(P,A):
        for l,x in zip(p["lines"],a):
            for j in range(1,len(l[0])):
                if rng.random()<x*peak: y=l[0][rng.integers(j)]; l[0][j]=tweak(y,rng) if rng.random()<.5 else y
    return P
def fill(words):
    i=0;o=[]
    for p in V:
        L=[]
        for l in p["lines"]: L.append(([words[(i+x)%len(words)] for x in range(len(l[0]))],l[1],l[2])); i+=len(l[0])
        o.append(dict(p,lines=L))
    return o
def seam(q):
    a,b=rd(f"seam_ZL_1_{q}"),rd(f"seam_ZL_23_{q}"); i=j=0;o=[]
    for p in V:
        L=[]
        for l in p["lines"]:
            k=len(l[0])
            if p["hand"]=="1": L.append(([a[(i+x)%len(a)] for x in range(k)],l[1],l[2])); i+=k
            else: L.append(([b[(j+x)%len(b)] for x in range(k)],l[1],l[2])); j+=k
        o.append(dict(p,lines=L))
    return o
def run(name,mk,n,K=1000):
    a=[];b=[];nr=[];lg=[]
    for s in range(n):
        P=mk(np.random.default_rng(100+s)); nr.append(near(P)); Q=prep(P); t=lines_test(Q,K); u=pages_test(Q,K); a.append(t[:2]); b.append(u); lg.append(t[2])
    a=np.array(a);b=np.array(b); f=lambda p:f"p<=.02 {np.mean(p<=.02):.2f} p<=.002 {np.mean(p<=.002):.2f}"
    say(f"{name:46s} n{n:3d} | LINES {f(a[:,0])} mean z {a[:,1].mean():5.2f} | PAGES {f(b[:,0])} mean z {b[:,1].mean():5.2f} | nearby reuse {np.mean(nr):.2f}")
if __name__=="__main__":
    if sys.argv[1]=="fakes":
        run("FAKE Voynich lines shuffled",shuf,24)
        for p in (.1,.2): run(f"FAKE copies from nearby lines {p:.0%}",lambda r:nearcopy(r,p),12)
        run("FAKE copies nearby 20%, half with a slip",lambda r:nearcopy(r,.2,.5),12)
        k=iter(range(1,9)); run("FAKE join-only text",lambda r:seam(next(k)),8)
        for f in ["selfcopy_1","selfcopy_2","naibbe","latin_clean","italian_clean","german_clean","spanish_clean"]:
            w=rd(f); run("text "+f,lambda r:fill(np.roll(np.array(w,object),-int(r.integers(len(w)))).tolist()),5)
    if sys.argv[1]=="plants":
        for m in ("lines","pages"):
            for k_ in (.1,.2,.3,.4): run(f"PLANT {m} attacks, peak {k_:.0%}",lambda r:attack(shuf(r),r,k_,m),12)
