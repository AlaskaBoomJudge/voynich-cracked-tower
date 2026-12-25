"""How likely by luck? (1) share explained by two groups against each text's own strengths dealt out at random; (2) agreement of the cross-word groups with inside-word vowels against random sign groups of the same sizes; (3) rival: pen shape (letters that begin with a curve)."""
import io,contextlib
src=open("vowels.py",encoding="utf8").read().split('print("text | tie')[0]; exec(src)
from math import comb
def pagree(v,a):
    al=a[0]+a[1]; n=len(al); k=len(a[0]); K=sum(x in v for x in al); m=agree(v,a); t=0
    for h in range(max(0,k+K-n),min(k,K)+1):
        s=(h+(n-k-(K-h)))/n
        if max(s,1-s)>=m-1e-9: t+=comb(K,h)*comb(n-K,k-h)/comb(n,k)
    return t
def null(P,K=20):
    p=[(x[-1],y[0]) for q in P for l in q for x,y in zip(l[0],l[0][1:])]; ca=Counter(a for a,_ in p);cb=Counter(b for _,b in p); A=[x for x,c in ca.items() if c>40];B=[x for x,c in cb.items() if c>40]; c=Counter(p); T0=np.array([[c[(x,y)] for y in B] for x in A],float); E=T0.sum(1,keepdims=True)*T0.sum(0,keepdims=True)/T0.sum(); r=np.clip(T0/E,.02,8); o=[]
    for _ in range(K):
        q=rng.poisson(E*rng.permutation(r.ravel()).reshape(r.shape)); o.append(groups([[([A[i],B[j]],0,0,0) for i in range(len(A)) for j in range(len(B)) for _ in range(min(q[i,j],400000))]])[0])
    return np.array(o)
print("text | share, random mean and highest of 20 | luck of agreement: ends, starts | if the vowels were put in alphabetical terms: ends in vowel group, starts in vowel group")
for n in["Vergil","Ovid","Macer","Aegidius","Archpoet songs (rhymed)","Yunus Emre (rhymed)","Italian","Spanish","German","Platearius prose","Naibbe","self-copying"]+[f"Voynich {t} {h}" for t in("ZL","IT") for h in"123"]:
    P=T[n]; s,a,b,S=groups(P); v=sukh(P); N=null(P); big=sum(map(len,P)); g=max(a,key=lambda _:0); va=max(a,key=lambda q:np.mean([x in v for x in q])); vb=max(b,key=lambda q:np.mean([x in v for x in q])); cl="oayCSecdsg"
    print(f"{n:24s} {s:.2f} ({N.mean():.2f}, {N.max():.2f}) | {pagree(v,a):.3f} {pagree(v,b):.3f} | {va} / {vb}"+(f" | same against curve-first letters {pagree(cl,a):.3f} {pagree(cl,b):.3f}" if "Voy" in n else ""),flush=True)
