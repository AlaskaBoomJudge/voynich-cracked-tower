"""How much does the word before tell about the next word, inside a line? Rules: WORD_TIES_PROTOCOL.md (fixed before any new manuscript was scored).
Usage: python -X utf8 -B ties.py > ties.txt"""
import sys,os,re,glob,random,collections,numpy as np
from voyrun import *
from fill import voy,seambook
N=21700; MB="../data/raw/medieval_books/"
def tie(s,K=100,shuf=None):
    """s = list of (piece, word). Pairs count only inside a piece. Alternate 500-word blocks: learn on one half, test on the other."""
    p=[a for a,_ in s]; w=[b for _,b in s]
    if shuf is not None:
        r=random.Random(shuf)
        for i in range(0,len(w),500): x=w[i:i+500]; r.shuffle(x); w[i:i+500]=x
    o=[]; same=[i for i in range(1,len(w)) if p[i]==p[i-1] and i%500]
    for k in(0,1):
        c=collections.Counter(w[i] for i in range(len(w)) if (i//500)%2==k); ix={x:i for i,(x,_) in enumerate(c.most_common(K))}; m=[np.zeros((K+1,K+1)) for _ in(0,1)]
        for i in same: m[((i//500)%2)!=k][ix.get(w[i-1],K),ix.get(w[i],K)]+=1
        a,b=m; p0=(a.sum(0)+.5)/(a.sum()+.5*(K+1))
        o.append(max(((b*np.log2((a+l*p0)/(a.sum(1,keepdims=True)+l)/p0)).sum()/b.sum()) for l in(10,30,100,300,1000,3000)))
    return 1000*np.mean(o)
def stretches(s,n,most=6): 
    k=max(1,min(most,len(s)//n)); step=(len(s)-n)//(k-1) if k>1 else 0; return [s[i*step:i*step+n] for i in range(k)]
def V(ed,h,seam=0):
    t=voy({"ZL":"data/raw/zl/ZL3b-n.txt","IT":"replication/IT2a-n.txt"}[ed],h)
    if seam: t=seambook(t,np.random.default_rng(seam*10+int(h)))
    return [((h,int(t.piece[i])),str(t.words[i])) for i in range(len(t.words))]
def aswritten(path,joinhyph=True):
    """one piece per line of the file; spelling untouched except capitals; punctuation dropped; a word hyphenated over a line end goes with the first line"""
    t=open(path,encoding="utf-8",errors="replace").read().lower(); t=re.sub(r"\[[^\]]*\]"," ",t)
    if joinhyph: t=re.sub(r"[-¬]\s*\n\s*(\S+)[ ]?",r"\1\n",t)
    return [(i,w) for i,l in enumerate(t.split("\n")) for w in (re.sub(r"^[^\w&⁊]+|[^\w&⁊]+$","",x) for x in re.sub(r"[.,;:/¶|!?()«»\"“”]"," ",l).split()) if w]
flat=lambda s:[(0,w) for _,w in s]
evened=lambda s:[(a,y) for a,w in s for y in (norm(w.replace("&","e")) or [w])[:1]]
def row(n,s,m=N):
    q=stretches(s,min(m,len(s))); a=[tie(x) for x in q]; print(f"{n:44s} {len(s):7d} words | {len(q)} x {len(q[0]):5d} | inside lines {np.mean(a):7.1f} (low {min(a):6.1f}) | shuffled {np.mean([tie(x,shuf=1) for x in q]):5.1f} | lines run together {np.mean([tie(flat(x)) for x in q]):7.1f} | spelling evened {np.mean([tie(evened(x)) for x in q]):7.1f}",flush=True)
if __name__=="__main__":
    vs={(e,h):sum((V(e,x) for x in h),[]) for e in("ZL","IT") for h in("23","2","3","1")}
    for n in(21700,10000,8000):
        print(f"# Voynich at {n} words")
        for (e,h),s in vs.items():
            if len(s)>=n: row(f"Voynich {e} scribes {h}",s,n)
    print("# look-alikes")
    for i in(1,2,3): row(f"seam book {i} (scribes 2, 3)",V("ZL","2",i)+V("ZL","3",i))
    print("# Castilian, tier B, on disk already")
    for f in sorted(glob.glob(MB+"castilian_*.txt")): row(os.path.basename(f)[10:-4],aswritten(f))
