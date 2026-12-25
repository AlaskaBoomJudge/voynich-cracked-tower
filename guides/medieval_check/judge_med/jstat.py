"""My own neighbour-tie check: how many bits a word does knowing the previous word save, learned on one half, tested on the other (common words only)."""
from jbase import *
def tie(s,K=100,shuf=None):
    if shuf is not None:
        r=random.Random(shuf); t=[]
        for a,x in [y for h in halves(s,500) for y in h]: x=list(x); r.shuffle(x); t.append((a,x))
        s=sorted(t,key=lambda z:z[0])
    H=halves(s,500); o=[]
    for A,B in((H[0],H[1]),(H[1],H[0])):
        c=collections.Counter(w for _,x in A for w in x); ix={w:i for i,(w,_) in enumerate(c.most_common(K))}
        def M(h):
            m=np.zeros((K+1,K+1))
            for _,x in h: u=[ix.get(w,K) for w in x]; np.add.at(m,(u[:-1],u[1:]),1)
            return m
        a,b=M(A),M(B); p0=(a.sum(0)+.5)/(a.sum()+.5*(K+1)); best=max(((b*np.log2((a+l*p0)/(a.sum(1,keepdims=True)+l)/p0)).sum()/b.sum()) for l in(10,30,100,300,1000,3000)); o.append(best)
    return np.mean(o)
T=[(f"Voynich {e} {h}",vtext(e,h)) for e in("ZL","IT") for h in("23","1")]+[(f"seam book {i}",vtext("ZL","23",i)) for i in(1,2)]+[(f"self-copying {i}",made(f"data__controls__selfcitation__selfcite_seed{i}.txt",20000)) for i in(1,2)]+[("Naibbe",made("data__controls__naibbe__greshko_nathist_output_ciphertext.txt",21700))]
T+=[(l,gospel(l,21700)) for l in("Spanish","English","German","Hungarian","Turkish","Hebrew","Korean")]+[(h[:30],cut(book(h),21700)) for v in HID.values() for h in v]
for n,s in T: print(f"{n:32s} saves {1000*tie(s):6.1f} thousandths of a bit a word | shuffled {1000*tie(s,shuf=1):5.1f}",flush=True)
