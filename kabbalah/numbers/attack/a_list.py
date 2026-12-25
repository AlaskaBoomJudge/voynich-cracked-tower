"""Attack on part 2: the case the study left out. Number = place of the word in a word list (alphabetical, or in order of first use), and places of words in a book. Same marks."""
import sys; sys.path[:0]=["kabbalah/numbers","pixels","numerals"]
from gem import *
if __name__=="__main__":
    V=voy(); N=10500; H=hebrew()[:N]; L=book("latin_herbarium_egerton747")[2000:2000+N]; S={}
    for n,x in(("Hebrew",H),("Latin",L)):
        a={w:i+1 for i,w in enumerate(sorted(set(x)))}; f={w:i+1 for i,w in enumerate(dict.fromkeys(x))}; S[n+" alphabetical list"]=[a[w] for w in x]; S[n+" list by first use"]=[f[w] for w in x]
    pl=book("latin_platearius_practica"); pos=defaultdict(list); r=np.random.default_rng(2)
    for i,w in enumerate(pl[:9999]): pos[w].append(i+1)
    S["Latin, places in a book"]=[int(r.choice(pos[w])) for w in pl[10000:40000] if w in pos][:N]
    S["uniform numbers to 9999"]=[int(i) for i in np.random.default_rng(1).integers(1,10000,N)]
    J=[]
    for h in "123":
        flat=[w for _,L_ in V[h] for l in L_ for w in l]; m=len(flat); D,vn=notation(flat); J.append(("VOYNICH",h,V[h]))
        for n,x in S.items(): J+=[(n+k,h,pour(V[h],[f(z) for z in x[:m]])) for k,f in((", Hebrew no.",heb),(", Voy. digits",vn))]
    with Pool(2) as p: R=p.map(job,J,chunksize=1)
    v={h:next(r for n,k,r in R if k==h and n=="VOYNICH") for h in "123"}; lo=[];hi=[]
    for i in range(18):
        x=[v[h][i] for h in "123"]; a,b=min(x),max(x)
        if i==10: a,b=-9,.03
        elif i==0: a,b=1-(1-a)*1.5,1-(1-b)/1.5
        else: a,b=(a/1.5 if a>0 else a*1.5),(b*1.5 if b>0 else b/1.5)
        lo.append(a);hi.append(b)
    for n in dict.fromkeys(n for n,_,_ in R):
        for m,h,r in R:
            if m==n: ok=[a<=x<=b for a,x,b in zip(lo,r,hi)]; c=[i for i in range(18) if i not in(13,15)]; print(f"{n+' '+h:<42}"+" ".join(f"{x:.3g}" for x in r)+f" | met {sum(ok[i] for i in c)}; missed {[i+1 for i in c if not ok[i]]}")
