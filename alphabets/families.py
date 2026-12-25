"""Merge signs one pair at a time while the bill falls: Voynich, languages, medieval books, ciphers, made-up text."""
from proof import *
import itertools, unicodedata, random
import voynich as V
from alph import core
def mods():
    s=iu.spec_from_file_location("units_proof",os.path.join(H,"..","units","proof.py")); m=iu.module_from_spec(s); s.loader.exec_module(m); return m
N=9000
def get(n):
    """returns (list of token tuples)"""
    k=n.split(":")
    if k[0] in("ZL","IT"): w=V.W(k[0],k[1]); return [tuple(core(x)) for x in w[:N]]
    m=mods()
    if k[0]=="lang": return [tuple((c,c) for c in w) for w in m.txt(k[1])[:N]]
    if k[0]=="book":
        import texts as T; W=[m.controls.cl(w) for x in T.manuscript(k[1]).values() for _,r in x for w,_ in r if m.controls.cl(w)]; return [tuple((c,c) for c in w) for w in W[:N]]
    if k[0]=="made": return [tuple(core(w)) for w in m.controls.words(k[1])[:N]]
    r=random.Random(5); W=m.txt(k[1])[:N]; c=[x for x,_ in collections.Counter("".join(W)).most_common()]
    if k[0]=="homophones":
        M={x:[x]+[x+"'"*j for j in range(1,3 if i<6 else 2 if i<12 else 1)] for i,x in enumerate(c)}; return [tuple((y,y) for y in (r.choice(M[x]) for x in w)) for w in W]
    if k[0]=="shapes":  # made-up words with the same first and second order letter habits
        D=collections.defaultdict(list)
        for w in W:
            s="^"+w+"$"
            for a,b in zip(s,s[1:]): D[a].append(b)
        out=[]
        while len(out)<N:
            s="";a="^"
            while True:
                a=r.choice(D[a])
                if a=="$": break
                s+=a
            if s: out.append(tuple((y,y) for y in s))
        return out
def job3(n):
    T=get(n); c=collections.Counter(u for t in T for u,_ in t); tot=sum(c.values()); L=[u for u,v in c.most_common(18) if v>=.004*tot]; o=3; m={}
    f=lambda mm:bill(T,lambda t:[(mm.get(u,u),s) for u,s in t],o)[0]
    b0=b=f({}); first=None; path=[]
    while len(L)>4:
        r=[]
        P=list(itertools.combinations(L,2)) if first is None else sorted({tuple(sorted((m.get(a,a),m.get(b,b)))) for a,b in keep if m.get(a,a)!=m.get(b,b)})
        for x,y in P:
            mm={k:(x if v==y else v) for k,v in m.items()}; mm[y]=x; r.append((f(mm)-b,x,y,mm))
        if not r: break
        r.sort(key=lambda q:q[0])
        if first is None: keep=[(q[1],q[2]) for q in r[:30]]
        if first is None: first=[(x+"="+y,round(d,3)) for d,x,y,_ in r]; neg=sum(d<0 for d,*_ in r)/len(r); med=r[len(r)//2][0]
        if r[0][0]>=-.002: break
        d,x,y,m=r[0]; b+=d; L.remove(y); path.append((x+"="+y,round(d,3)))
    G=collections.defaultdict(list)
    for u,v in c.most_common(18):
        if v>=.004*tot: G[m.get(u,u)].append(u)
    return n,len(T),b0,b,neg,med,first[:8],[g for g in G.values()]
def out(n):
    n,k,b0,b,neg,med,first,G=job3(n); s=f"\n{n[-60:]}  {k} words. bill {b0:.2f} -> {b:.2f}; pairs cheaper as one {100*neg:.0f}%, middle pair {med:+.3f}\n   first: {first}\n   families: {[' '.join(g) for g in G if len(g)>1]}  alone: {' '.join(g[0] for g in G if len(g)==1)}"
    with open(os.path.join(H,"families.txt"),"a",encoding="utf-8") as f: f.write(s+"\n")
if __name__=="__main__":
    J=["ZL:1","ZL:2","ZL:3","made:data__controls__selfcitation__selfcite_seed1.txt","made:data__controls__naibbe__greshko_nathist_output_ciphertext.txt","lang:Italian","book:gr1","homophones:Pliny","shapes:Pliny","book:m11","IT:3","IT:2","IT:1","lang:Pliny","lang:German","homophones:Italian","shapes:Italian","book:b4","book:w1","made:data__controls__selfcitation__selfcite_seed2.txt","made:data__controls__naibbe__naibbe_caesar_ciphertext_lines.txt","homophones:German","lang:Caesar"]
    from concurrent.futures import ProcessPoolExecutor
    with ProcessPoolExecutor(5) as p:
        for _ in p.map(out,J): pass
