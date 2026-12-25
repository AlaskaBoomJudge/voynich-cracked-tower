"""Harder look-alikes: same words, same place in the line, same tie between word end and next word start. Pairs inside a line only."""
from own import *
import exam as X
def getlines(ed,hs):
    from fill import voy
    f={"ZL":"data/raw/zl/ZL3b-n.txt","IT":"replication/IT2a-n.txt"}[ed]; out=[];cur=None
    for h in hs:
        t=voy(f,h)
        for i in range(len(t.words)):
            k=(h,str(t.page[i]),int(t.piece[i]))
            if k!=cur: cur=k; out.append((k,[]))
            out[-1][1].append(str(t.words[i]))
    return out
def pos(j,n): return "s" if j==0 else "e" if j==n-1 else "2" if j==1 else "m"
def book(L,seed,ends=2,starts=2,byhand=True):
    """resample each word given (place in line, last signs of the word before) -> first signs, then a word with those first signs from the same place and scribe"""
    r=random.Random(seed); q=collections.defaultdict(list); by=collections.defaultdict(list)
    for (h,_,_),x in L:
        for j,w in enumerate(x):
            p=(h,pos(j,len(x))); by[p,w[:starts]].append(w); q[p,x[j-1][-ends:] if j else ""].append(w[:starts])
    o=[]
    for (h,a,b),x in L:
        y=[]
        for j in range(len(x)):
            p=(h,pos(j,len(x))); c=q.get((p,y[-1][-ends:] if j else "")) or q[p,x[j-1][-ends:] if j else ""]; y.append(r.choice(by[p,r.choice(c)]))
        o.append(((h,a,b),y))
    return o
def swap(L,seed):
    """keep every line's words, shuffle their order except first and last"""
    r=random.Random(seed); o=[]
    for k,x in L: m=x[1:-1]; r.shuffle(m); o.append((k,x[:1]+m+x[-1:] if len(x)>1 else x))
    return o
def lhalves(s,b=500):
    h=[[],[]]; k=n=0
    for c,x in s:
        h[k].append((c,x)); n+=len(x)
        if n>=b: n=0; k=1-k
    return h
def fake(s):  # cut running text into lines of the Voynich's lengths
    W=[w for _,x in s for w in x]; o=[];i=0
    for k,x in getlines("ZL","23"):
        if i>=len(W): break
        o.append((k,W[i:i+len(x)])); i+=len(x)
    return o
if __name__=="__main__":
    import own,ruler; ruler.halves=lhalves
    C=fake(cut(P("columella*.tess"),20000)); print("pairs inside a line only | by kind | at distance 1, 2, 3")
    def pr(k,L): a,b,c=decomp(L); print(f"{k:44s} {a:+5d} | {b} | {c}",flush=True); return a,c
    pr("Columella in Voynich-length lines",C)
    for k in(2,3,5): pr(f"  with {k} spellings",split(C,300,k))
    for hs in("23","2","3","1"):
        for ed in("ZL","IT"):
            L=getlines(ed,hs); pr(f"Voynich {ed} {hs}",L)
            for nm,f in(("tie+place, 2 signs",lambda i:book(L,i)),("tie+place, 3 ends 3 starts",lambda i:book(L,i,3,3)),("whole word before, 2 starts",lambda i:book(L,i,99,2)),("order in line shuffled",lambda i:swap(L,i))):
                R=[decomp(f(i)) for i in range(1,7)]; print(f"   {nm:41s} {np.mean([r[0] for r in R]):+5.0f} (from {min(r[0] for r in R)} to {max(r[0] for r in R)}) | distances {np.mean([r[2] for r in R],0).round().tolist()}",flush=True)
