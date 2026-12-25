from c5 import *
import time
out=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"practice.txt"),"w",encoding="utf8")
def say(*a): s=" ".join(map(str,a)); print(s,flush=True); out.write(s+"\n"); out.flush()
B=voyb("ZL"); rng=np.random.default_rng(1); O=shuffles(B,1000,rng); cp=comps(B); N=len(B.P)
say("pages",N,"consecutive pairs",len(B.pairs),"sheets",len(B.sheets),"signs","".join(B.signs)); say("family sizes",sorted(map(len,B.fam.values()),reverse=True))
say("spread of look: sheet part, page part, word noise (trace, noise units):",*[f"{np.trace(B.white.T@A@B.white)*np.median(B.n):.2f}" for A in cp],B.white.shape[1])
def line(n,r):
    p=np.array([x[0] for x in r]); k=[x[1] for x in r]; say(f"{n:44s} trials {len(r):3d} | p<=.02: G {np.mean(p[:,0]<=.02):.2f} D {np.mean(p[:,1]<=.02):.2f} | p<=.002: G {np.mean(p[:,0]<=.002):.2f} D {np.mean(p[:,1]<=.002):.2f} | median p G {np.median(p[:,0]):.3f} D {np.median(p[:,1]):.3f} | types chosen {int(np.median(k))} ({min(k)}-{max(k)})"+(f" | types vs letters agreement {np.mean([x[2] for x in r]):.2f}" if len(r[0])>2 else ""))
r=[]
for _ in range(40):
    s=latin(rng,B.P[-1]["idx"]+1)[[p["idx"] for p in B.P]]; u,t=np.unique(s,return_inverse=True); r.append((test(B,t,len(u),O)[0],len(u)))
line("true letters handed over",r)
for e in (.1,.2,.3,.5):
    r=[]
    for _ in range(30):
        s=latin(rng,B.P[-1]["idx"]+1)[[p["idx"] for p in B.P]]; u,t=np.unique(s,return_inverse=True); m=rng.random(N)<e; t=t.copy(); t[m]=rng.permutation(t[m]); r.append((test(B,t,len(u),O)[0],len(u)))
    line(f"true letters, {e:.0%} of pages misread",r)
def ari(a,b):
    n=np.zeros((a.max()+1,b.max()+1)); np.add.at(n,(a,b),1); c=lambda x:(x*(x-1)/2).sum(); s=c(n);x=c(n.sum(1));y=c(n.sum(0));e=x*y/(len(a)*(len(a)-1)/2); return (s-e)/((x+y)/2-e)
def go(C): t,k,_=types(C,rng); return t,k
t0=time.time()
for f in (0,.5):
    r=[]
    for _ in range(40):
        C=synth(B,rng,face=f,comp=cp); t,k=go(C); r.append((test(C,t,k,O)[0],k))
    line(f"FAKE sheet pattern, facing likeness {f}",r)
for m in (1,2,4,8):
    r=[]
    for _ in range(20):
        s=latin(rng,B.P[-1]["idx"]+1)[[p["idx"] for p in B.P]]; C=synth(B,rng,letters=s,mult=m,comp=cp); t,k=go(C); u,v=np.unique(s,return_inverse=True); r.append((test(C,t,k,O)[0],k,ari(t,v)))
    line(f"PLANT Latin, one letter a page, spread x{m}",r)
say("seconds",round(time.time()-t0))
T=os.path.join(R,"recut","texts"); W=[w for p in B.P for l in p["lines"] for w in l]
def rd(f): return [w for l in open(f,encoding="utf8") for w in l.split()]
r=[]
for q in range(1,9):
    a=rd(f"{T}/seam_ZL_1_{q}.txt"); b=rd(f"{T}/seam_ZL_23_{q}.txt"); P=[];i=j=0
    for p in B.P:
        L=[]
        for l in p["lines"]:
            if p["hand"]=="1": L.append(a[i:i+len(l)]); i+=len(l)
            else: L.append([b[(j+x)%len(b)] for x in range(len(l))]); j+=len(l)
        P.append(dict(p,lines=[l for l in L if l]))
    C=Book(P); t,k=go(C); r.append((test(C,t,k,shuffles(C,1000,rng))[0],k))
line("FAKE join-only text",r)
for f in ["selfcopy_1","selfcopy_2","naibbe","latin_clean","italian_clean","german_clean","spanish_clean"]:
    w=rd(f"{T}/{f}.txt"); r=[]
    for q in range(4):
        w2=w[q*5000:]+w[:q*5000]; w2=w2+w2; C=Book(recut(B,w2)); t,k=go(C); r.append((test(C,t,k,shuffles(C,1000,rng))[0],k))
    line(f"text {f} (4 starts)",r)
