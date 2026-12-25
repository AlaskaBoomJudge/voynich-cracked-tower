from core import *
from multiprocessing import Pool
import re
HB=dict(mem=.9,page=1,pos=2)
def shuf(w,k): w=list(w); random.Random(k).shuffle(w); return w
def O(b,k,s,div=3): m=own(b,k,s,div); return lambda w,r:m[w]
def syl(b): return [y for w in b for y in (re.findall(r"[^aeiouyv]*[aeiouyv]+(?:[^aeiouyv]+$)?",w) or [w])][:21700]
def let(b): return [c for w in b for c in w][:21700]
def pai(b): s="".join(b); return [s[i:i+2] for i in range(0,len(s),2)][:21700]
def filler(b,p,seed,hb):
    r=random.Random(seed); m=own(b,7,seed); n=21700; o=[]; i=0
    while len(o)<n and i<len(b):
        if r.random()<p: o.append("\0")
        else: o.append(b[i]); i+=1
    L0=write(b,lambda w,r:m[w],seed,3); pool=fl(L0)
    return write(o,lambda w,r:m[w] if w!="\0" else r.choices(pool,k=40),seed,3,**hb)
def cutjoin(L,p,seed):
    r=random.Random(seed); X=[]
    for x in L:
        o=[]
        for w in x:
            if o and r.random()<p: o[-1]+=w
            elif len(w)>3 and r.random()<p: i=r.randrange(2,len(w)-1); o+=[w[:i],w[i:]]
            else: o.append(w)
        X.append(o)
    return X
def make(kind,n,s):
    b=book(n); sd=1000*s+hash_(n)
    if kind=="own7": return write(b,O(b,7,sd),sd,3)
    if kind=="own1": return write(b,O(b,1,sd),sd)
    if kind=="own7 habits": return write(b,O(b,7,sd),sd,3,**HB)
    if kind=="own3 habits": return write(b,O(b,3,sd),sd,3,**HB)
    if kind=="own7 habits SHUFFLED": b=shuf(b,sd); return write(b,O(b,7,sd),sd,3,**HB)
    if kind=="own15 habits": return write(b,O(b,15,sd),sd,3,**HB)
    if kind=="own30 habits": return write(b,O(b,30,sd,2),sd,3,**HB)
    if kind.startswith("stock"):
        if "SHUFFLED" in kind: b=shuf(b,sd)
        k=int(re.findall(r"\d+",kind)[0]); g,wt=stockmap(b,k,sd); return write(b,g,sd,2,wt=wt,**(HB if "habits" in kind else {}))
    if kind=="syllables own7": u=syl(b); return write(u,O(u,7,sd),sd,3)
    if kind=="syllables own30 habits": u=syl(b); return write(u,O(u,30,sd,8),sd,3,**HB)
    if kind=="letters /100": u=let(b); return write(u,O(u,60,sd,100),sd,3)
    if kind=="letters /25 habits": u=let(b); return write(u,O(u,100,sd,25),sd,3,**HB)
    if kind=="letter pairs": u=pai(b); return write(u,O(u,30,sd,20),sd,3)
    if kind.startswith("filler"): return filler(b,int(kind.split()[1])/100,sd,HB if "habits" in kind else {})
    if kind=="cut and joined 20%": return cutjoin(write(b,O(b,7,sd),sd,3),.2,sd)
    if kind=="cut and joined 10%": return cutjoin(write(b,O(b,7,sd),sd,3),.1,sd)
    if kind.startswith("lines real"):
        p=int(kind.split()[2])/100; X=write(b,O(b,7,sd),sd,3); Y=lseam(X,sd); r=random.Random(sd); return [x if r.random()<p else y for x,y in zip(X,Y)]
    if kind=="new table every 500":
        t={}; i=[0]; K=O(b,7,sd); ms=[]; c=collections.Counter(b); r0=random.Random(sd); ty=[w for w,_ in c.most_common()]
        for z in range(50): # words of like frequency trade tables
            p=[]
            for j in range(0,len(ty),20): x=ty[j:j+20]; r0.shuffle(x); p+=x
            ms.append(dict(zip(ty,p)))
        def g(w,r): z=ms[i[0]//500][w]; i[0]+=1; return K(z,r)
        return write(b,g,sd,3)
    if kind=="order shuffled in line": X=write(b,O(b,7,sd),sd,3); r=random.Random(sd); return write([w for x in like(b,V) for w in r.sample(x,len(x))],O(b,7,sd),sd,3)
def hash_(n): return sum((i+1)*ord(c) for i,c in enumerate(n))%997
def job(a):
    kind,n,s=a; L=make(kind,n,s); r=run(L); return a,r["K"],r["var"],r["z"],carry(L,6),looks(L),sum(map(len,L))
if __name__=="__main__":
    ks=[k for k in ["own7","own7 habits","own3 habits","own7 habits SHUFFLED","own15 habits","own30 habits","stock5","stock5 habits","stock5 habits SHUFFLED","stock10 habits","syllables own7","syllables own30 habits","letters /100","letters /25 habits","letter pairs","filler 20","filler 35","filler 50","filler 35 habits","cut and joined 10%","cut and joined 20%","lines real 50","lines real 25","new table every 500","order shuffled in line"]]
    J=[(k,n,s) for k in ks for n in FR for s in ((1,2) if k in("own7 habits","stock5 habits") else (1,))]; R=[]
    with Pool(5) as p:
        for x in p.imap(job,J):
            R.append(x); a,K,v,z,c,l,n=x
            print(f"{a[0]:26s} {a[1]:11s} {n}w K{K} {100*v:4.1f}% rep {z[0]:5.1f} grp {z[3]:5.1f} ({z[1]:.1f} {z[2]:.1f}) carry {c[0]:.1f}/{c[1]:.1f} kinds {l[0]} page {l[1]:.1f} first {l[2]:.2f} last {l[3]:.2f}",flush=True)
    pickle.dump(R,open("ab.pkl","wb"))
