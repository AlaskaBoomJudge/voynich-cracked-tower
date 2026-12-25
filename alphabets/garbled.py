"""A real language read with a wrong alphabet: does it look like the Voynich? Measures: share of sign pairs cheaper as one, middle pair, bits a word, uncertainty of next sign."""
from families import *
def garble(n,kind,seed):
    W=mods().txt(n)[:N]; r=random.Random(seed); c=[x for x,_ in collections.Counter("".join(W)).most_common()]
    if kind=="as is": return ["".join(w) for w in W]
    if kind in("split","split+lumped","split+shapes","all three"):
        M,var,trig,comp=design(W,r); out=["".join(M[x] for x in w) for w in W]
        if kind in("split+lumped","all three"):
            g=[x for x,_ in collections.Counter("".join(out)).most_common(16)]; q=r.sample(g,10); m={ord(b):a for a,b in zip(q[::2],q[1::2])}; out=[w.translate(m) for w in out]
        if kind in("split+shapes","all three"):
            g=[x for x,_ in collections.Counter("".join(out)).most_common(8)]; out=["".join(x.upper() if x in g and r.random()<.35 else x for x in w) for w in out]
        return out
    if kind=="strokes 9 kinds":  # every letter a string of 1-3 strokes from 9
        G="abcdefghi"; S=set(); M={}
        for i,x in enumerate(c):
            while True:
                y="".join(r.choice(G) for _ in range(1 if i<4 else 2 if i<14 else 3))
                if y not in S: break
            S.add(y); M[x]=y
        return ["".join(M[x] for x in w) for w in W]
    if kind=="lumped to 10": m={x:c[i%10] for i,x in enumerate(c)}; return ["".join(m[x] for x in w) for w in W]
def measure(a):
    if a[0]=="V": T=[tuple(core(x)) for x in V.W(a[1],a[2])[:N]]; nm=f"Voynich {a[1]} {a[2]}"
    elif a[0]=="G": T=get(a[1]); nm=a[1][-48:]
    else: T=[tuple((x,x) for x in w) for w in garble(*a[1:])]; nm=f"{a[1]}, {a[2]}, {a[3]}"
    c=collections.Counter(u for t in T for u,_ in t); tot=sum(c.values()); L=[u for u,v in c.most_common(16) if v>=.004*tot]; f=lambda mm:bill(T,lambda t:[(mm.get(u,u),s) for u,s in t],3)[0]; b0=f({}); d=sorted(f({y:x})-b0 for x,y in itertools.combinations(L,2))
    B=collections.Counter();P=collections.Counter()
    for t in T:
        s=["^"]+[u for u,_ in t]+["$"]
        for x,y in zip(s,s[1:]): B[x,y]+=1;P[x]+=1
    h2=-sum(v*math.log2(v/P[x]) for (x,_),v in B.items())/sum(B.values()); return nm,a[2] if a[0]=="L" else a[0],len(c),b0,sum(x<0 for x in d)/len(d),d[len(d)//2],h2
if __name__=="__main__":
    K=["as is","split","split+lumped","split+shapes","all three","strokes 9 kinds","lumped to 10"]
    J=[("V","ZL",h) for h in"123"]+[("G",x) for x in("shapes:Pliny","shapes:Italian","homophones:Pliny","made:data__controls__naibbe__greshko_nathist_output_ciphertext.txt","made:data__controls__selfcitation__selfcite_seed1.txt")]+[("L",n,k,s) for k in K for n in("Pliny","Italian","German") for s in((1,) if k in("as is","lumped to 10") else (1,2))]
    from concurrent.futures import ProcessPoolExecutor
    print("text | kinds of sign | bits a word | pairs cheaper as one | middle pair | next-sign uncertainty")
    with ProcessPoolExecutor(6) as p:
        for nm,g,k,b,neg,med,h2 in p.map(measure,J): print(f"{nm:50s} {k:3d} | {b:5.2f} | {100*neg:3.0f}% | {med:+.3f} | {h2:.2f}",flush=True)
