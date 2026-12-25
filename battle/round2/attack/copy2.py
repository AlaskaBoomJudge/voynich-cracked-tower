"""Copying count again on fresh texts, own code: % of words in runs of 4+ that follow the learning sheets in order, one sign of slack; and the same after shuffling the text's words."""
from recount import *
def near(a,b):
    a,b=cut(a),cut(b)
    if a==b: return True
    if abs(len(a)-len(b))>1: return False
    if len(a)==len(b): return sum(x!=y for x,y in zip(a,b))<=1
    if len(a)>len(b): a,b=b,a
    return any(b[:i]+b[i+1:]==a for i in range(len(b)))
def runs(t,L):
    ia={w:i for i,w in enumerate(dict.fromkeys(t))}; ib={w:i for i,w in enumerate(dict.fromkeys(L))}; N=np.array([[near(x,y) for y in ib] for x in ia]); Lx=np.array([ib[w] for w in L]); o=[]
    for sh in (0,1,2):
        A_=t[:]; random.Random(sh).shuffle(A_) if sh else None; p=np.zeros(len(Lx)+1,int); cov=np.zeros(len(A_),bool)
        for i,w in enumerate(A_):
            c=np.zeros_like(p); m=N[ia[w]][Lx]; c[1:][m]=p[:-1][m]+1; k=c.max()
            if k>=4: cov[i-k+1:i+1]=True
            p=c
        o.append(100*cov.mean())
    return o[0],(o[1]+o[2])/2
W_=lambda t:[w for p in t for _,l in p for w in l]
if __name__=="__main__":
    for r in RS:
        L=W_(read(G/f"{r}.learn.txt")[0]); a,b=runs(W_(read(G/f"{SWAP[r]}.learn.txt")[0]),L); s=f"{r} real pages {a:.1f} (shuffled {b:.1f})"
        for i in ("skribe","drift","chain"):
            x=np.mean([runs(W_(t),L) for t in read(A/f"w/new/texts/{i}.{r}.txt")[:8]],axis=0); s+=f" | {i} {x[0]:.1f} ({x[1]:.1f})"
        print(s,flush=True)
