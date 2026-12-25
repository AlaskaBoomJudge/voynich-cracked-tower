"""Rhyme inside running text at unknown distance. Idea: verse has a beat, so equal endings come back after a
near-constant number of LETTERS. Curve = how often two different words g letters apart share an ending (rare endings
count more). A rhyme is a bump at some g above the gaps on both sides; grammar and topic fade smoothly instead.
Null: words shuffled within 60-word stretches, only among words in the same place of the written line
(first / last / middle), so the manuscript's own line rhythm stays in the null."""
import sys,os; sys.path.insert(0,os.getcwd()); sys.path.insert(0,os.path.join(os.getcwd(),"attack/rhyme"))
from practice import *
G0,G1=0,95; LO,HI=14,62
def curve(e,wid,ln,wt,brk=None):
    end=np.cumsum(ln); S=np.zeros(G1); C=np.zeros(G1)
    for d in range(1,22):
        g=end[d:]-end[:-d]; ok=(g<G1)&(wid[d:]!=wid[:-d])
        if not ok.any(): break
        g=g[ok]; a=e[d:][ok]; m=a==e[:-d][ok]; S+=np.bincount(g,np.where(m,wt[a],0),G1)[:G1]; C+=np.bincount(g,minlength=G1)[:G1]
    return S,C
def bump(S,C,h):
    cs=np.concatenate([[0],np.cumsum(S)]); cc=np.concatenate([[0],np.cumsum(C)]); g=np.arange(LO,HI+1); r=lambda a,b:(cs[b+1]-cs[a],cc[b+1]-cc[a])
    s,c=r(g-h,g+h); s1,c1=r(g-h-6,g-h-1); s2,c2=r(g+h+1,g+h+6); return s/np.maximum(c,1)-.5*(s1/np.maximum(c1,1)+s2/np.maximum(c2,1))
def prep(lines):
    w=[x for l in lines for x in l]; pc=np.array([0 if j==0 else 1 if j==len(l)-1 else 2 for l in lines for j in range(len(l))]); return w,pc
def inner2(lines,K=200,seed=1,feats=(1,2)):
    """lines = list of word lists as written; returns z of the best bump, its gap in letters"""
    r=np.random.default_rng(seed); w,pc=prep(lines); wid,_=codes(w); ln=np.array([len(x) for x in w]); n=len(w); grp=(np.arange(n)//60)*3+pc
    F=[]
    for f in feats:
        e,k=codes([x[-f:] for x in w]); p=np.bincount(e)/n; F.append((e,-np.log(p)))
    def sc(q):
        o=[]
        for e,wt in F:
            S,C=curve(e[q],wid[q],ln[q],wt); o+=[bump(S,C,h) for h in(0,1,2)]
        return np.array(o)
    base=np.argsort(grp,kind="stable"); t=sc(np.arange(n)); N=[]
    for _ in range(K):
        q=np.empty(n,int); q[base]=np.argsort(r.random(n)+grp,kind="stable"); N.append(sc(q))
    N=np.array(N); m,s=N.mean(0),N.std(0); z=(t-m)/s; b=((N-m)/s).reshape(K,-1).max(1); i=np.unravel_index(z.argmax(),z.shape); return (z.max()-b.mean())/b.std(),LO+int(i[1]),int(i[0])
def poured(words,shape):
    """shape = letters per written line"""
    o=[];i=0
    for T in shape:
        c=0;l=[]
        while i<len(words) and c<T: l.append(words[i]);c+=len(words[i]);i+=1
        if not l: break
        o.append(l)
    return o
SH=[sum(map(len,l[0])) for h in("1","23") for p in voy("zl/ZL3b-n.txt",h) for l in p]
ws=lambda P:[x for p in P for l in p for x in l[0]]
if __name__=="__main__":
    T=[(n,ws(P),1) for n,P in RH.items()]+[(n,ws(P),0) for n,P in {**UN,**PR}.items()]
    for f in("latin_clean","italian_clean","german_clean","seam_ZL_1_1","seam_ZL_23_1"): T.append((f,[x for l in open(f"../recut/texts/{f}.txt",encoding="utf8") for x in l.split()],0))
    for n,w,rh in T:
        for N in(4200,10000):
            if N==10000 and len(w)<6000: continue
            P=[w[i:i+N] for i in range(0,max(1,len(w)-N//2),N)][:5]
            print(f"{'RHYMED ' if rh else 'control'} {n:26s} {N:6d} words:"," ".join("%.1f(g%d,%d)"%inner2(poured(x,SH),100) for x in P),flush=True)
