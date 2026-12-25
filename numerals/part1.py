import sys; sys.path[:0]=["numerals","pixels"]
from slots import *; import re
from multiprocessing import Pool
def roman(n,style="sub"):
    if n>=5000: return roman(n//1000,"add")+"M"+(roman(n%1000,style) if n%1000 else "")
    if style=="sub": T=((1000,"m"),(900,"cm"),(500,"d"),(400,"cd"),(100,"c"),(90,"xc"),(50,"l"),(40,"xl"),(10,"x"),(9,"ix"),(5,"v"),(4,"iv"),(1,"i"))
    else: T=((1000,"m"),(500,"d"),(100,"c"),(50,"l"),(10,"x"),(5,"v"),(1,"i"))
    o=""
    for v,t in T:
        while n>=v: o+=t; n-=v
    if style=="med" and o.endswith("i"): o=o[:-1]+"j"
    return o
def score(a):
    name,types,seed=a; rng=np.random.default_rng(seed); types=[types[i] for i in rng.permutation(len(types))][:2400]; h=len(types)//2; tr,te=types[:h],types[h:]
    m=Slots(tr).best(rng); cov=np.mean([m.prob(w)>0 for w in te]); cap=m.capacity(rng); allc=sum(m.prob(w)>0 for w in types)
    V=[v for v in(m.viterbi(w) for w in types) if v]; D=np.array([[m.ids[f] for f in v] for v in V]); use=[k for k in range(m.K) if len(m.forms[k])>1]
    ev=[]; 
    for k in use: c=np.bincount(D[:,k]).astype(float); c=c[c>0]/c.sum(); ev.append(2**-(c*np.log2(c)).sum()/len(m.forms[k]))
    dep=0
    for x in range(len(use)):
        for y in range(x): a_,b_=D[:,use[x]],D[:,use[y]]; dep+=mi(a_,b_)-np.mean([mi(a_,rng.permutation(b_)) for _ in range(5)])
    ch=Chain(tr); bs=np.mean([m.bits(w) for w in te]); bc=np.mean([ch.bits(w) for w in te])
    return name,len(types),m.K,[len(d) for d in m.forms],cov,cap,allc/cap,np.mean(ev),dep,bs,bc,[sorted(d,key=d.get,reverse=True)[:12] for d in m.forms]
def show(r): print(f"{r[0]:<34}{r[1]:>5} K{r[2]} {str(r[3]):<30} cover {r[4]:.2f} capacity {r[5]:>12,.0f} fill {r[6]:.4f} even {r[7]:.2f} depend {r[8]:.2f} | bits slots {r[9]:.1f} chain {r[10]:.1f} gain {r[10]-r[9]:+.2f}",flush=True)
def planted(seed,noise):
    rng=np.random.default_rng(seed); K=rng.integers(3,6); S="abcdefghijklmnop"[:rng.integers(9,16)]; L=[]
    for k in range(K):
        own=rng.choice(list(S),rng.integers(2,5),replace=False); d={""} if rng.random()<.8 else set()
        while len(d)<rng.integers(4,10): d.add("".join(rng.choice(own,rng.integers(1,4))))
        L.append(sorted(d))
    cap=np.prod([len(l) for l in L]); T=set()
    for _ in range(200000):
        T.add("".join(l[rng.integers(len(l))] for l in L))
        if len(T)>=min(2400,.7*cap): break
    T=sorted(T-{""}); 
    if noise: 
        for i in range(len(T)):
            if rng.random()<noise: w=T[i]; j=rng.integers(len(w)); T[i]=w[:j]+str(rng.choice(list(S)))+w[j+rng.integers(2):]
        T=sorted(set(T))
    return T,cap
def first(words,n=2400):
    o=[];s=set()
    for w in words:
        if w not in s: s.add(w); o.append(w)
        if len(o)==n: break
    return o
def book(f): return re.findall(r"[a-zçñ]+",open(f"data/raw/medieval_books/{f}.txt",encoding="utf8",errors="replace").read().lower().replace("v","u").replace("j","i"))
def rd(f): return [w for l in open(f,encoding="utf8") for w in l.split()]
if __name__=="__main__":
    J=[]
    if sys.argv[1]=="practice":
        info={}
        for n in(0,.1):
            for s in range(10): T,c=planted(s,n); info[f"planted {s} noise {n} true cap {c}"]=c; J.append((f"planted {s} noise {n} true cap {c}",T,s))
        with Pool(4) as p:
            ok=Counter()
            for r in p.imap(score,J): show(r); n="noise 0.1" in r[0]; ok[n]+=(r[4]>=.9-.1*n) and 1/3<r[5]/info[r[0]]<3; 
        print("passed clean",ok[False],"damaged",ok[True])
    else:
        from dig import sel,PG
        from make import join
        v={h:[w for p in sel(h) for l in p[1] for w in l[0] if "?" not in w] for h in("1","23")}; rng=np.random.default_rng(5)
        for h in v: J.append((f"Voynich scribe {h}",first(v[h],9999),1)); J.append((f"Voynich scribe {h}, seen 2+ times",[w for w,c in Counter(v[h]).items() if c>1],1))
        for st in("sub","add","med"): J.append((f"Roman 1-999 {st}",[roman(i,st) for i in range(1,1000)],1)); J.append((f"Roman 1-5000 {st}",[roman(i,st) for i in range(1,5000)],1))
        la=book("latin_herbarium_egerton747"); J+= [("Latin",first(la),1),("Castilian",first(book("castilian_chirino_espejo_menor_dano_medicina")),1),("German",first([w.lower() for w in rd("recut/texts/german_clean.txt")]),1),("Naibbe cipher",first([join(w) for w in rd("recut/texts/naibbe.txt")]),1),("Self-copying program",first([join(w) for w in rd("recut/texts/selfcopy_1.txt")]),1)]
        for n,t in(("Voynich 2+3",first(v["23"],9999)),("Latin",first(la,5000))): c=Chain(t); J.append((f"letter chain of {n}",first(c.make(rng) for _ in range(20000)),1))
        with Pool(4) as p:
            for r in p.imap(score,J): show(r); print("      ",r[11])
