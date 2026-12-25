"""Voynich rows for process.py, plus measure 4 (cycles)"""
from process import *
def spec(a):
    """largest peak of each variable's beat (period 4 to 2,000 words), tested against reshuffled text"""
    n,L=a; s=M(L,VF); r=np.random.default_rng(3); fr=np.arange(1,s.n//2+1)/s.n; ok=(1/fr>=4)&(1/fr<=2000); out=[]
    for f in range(6):
        v=np.stack([(s.X[f]==c).astype(float) for c in range(s.X[f].max()+1) if (s.X[f]==c).mean()>.02])
        P=lambda p:sum((np.abs(np.fft.rfft(q[p]-q.mean()))[1:s.n//2+1]**2)/q.var() for q in v)[ok]/s.n
        t=P(np.arange(s.n)); mx=np.array([P(s.shuf(r)).max() for _ in range(300)]); i=t.argmax(); out.append((1/fr[ok][i],t[i]/np.median(mx),(mx>=t[i]).mean()))
    return n,out
if __name__=="__main__":
    J=[(("VOYNICH","scribes",h,e),VO[e,h],"V") for h in("23","1") for e in("ZL","IT")]
    H=[]
    for h in("23","1"):
        for e in("ZL","IT"):
            L=VO[e,h]; k=len(L)//2; H+=[((h,e,"first half"),L[:k]),((h,e,"second half"),L[k:])]
    with Pool(8) as p:
        for n,o in p.imap(go,J): show(n,o); print("    all: "+" ".join(f"{k} {v[0]:.2f}({v[1]:.0f})" for k,v in o.items()))
        print("cycles: strongest beat in words, height over reshuffled (share of reshuffles at least as high)")
        for n,o in p.imap(spec,H): print(f"{' '.join(n):24s} "+" | ".join(f"{k} {a:.0f}w x{b:.1f} ({c:.3f})" for k,(a,b,c) in zip(("tall","ch/sh","e","i","d","end"),o)),flush=True)
