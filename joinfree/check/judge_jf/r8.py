"""cycles with 3000 reshuffles; e step at 1 apart"""
import sys; sys.argv=["x"]
from process import *
def spec(a):
    n,L=a; s=M(L,VF); r=np.random.default_rng(8); fr=np.arange(1,s.n//2+1)/s.n; ok=(1/fr>=4)&(1/fr<=2000); o=[]
    for f in range(6):
        v=np.stack([(s.X[f]==c).astype(float) for c in range(s.X[f].max()+1) if (s.X[f]==c).mean()>.02]); v=(v-v.mean(1,keepdims=True))/v.std(1,keepdims=True)
        P=lambda p:(np.abs(np.fft.rfft(v[:,p],axis=1))[:,1:s.n//2+1]**2).sum(0)[ok]/s.n
        t=P(np.arange(s.n)); mx=np.array([P(s.shuf(r)).max() for _ in range(3000)]); i=t.argmax(); o.append((round(1/fr[ok][i]),(1+(mx>=t[i]).sum())/3001))
    return n,o
if __name__=="__main__":
    J=[]
    for h in("23","1"):
        for e in("ZL","IT"): L=VO[e,h]; k=len(L)//2; J+=[(f"{h} {e} first",L[:k]),(f"{h} {e} second",L[k:])]
    J+=[("memory fake first",maker(V,"memory",.28,5)[:1282]),("no memory first",lseam(V,5)[:1282])]
    with Pool(5) as p:
        for n,o in p.imap(spec,J): print(f"{n:20s}"+" | ".join(f"{k} {a}w p={b:.4f}" for k,(a,b) in zip(("tall","ch/sh","e","i","d","end"),o)),flush=True)
