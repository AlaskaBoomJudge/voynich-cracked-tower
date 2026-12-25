"""How tightly does the end of a word fix the start of the next, and does dropping one side remove it? Counts are learned on one half, tested on the other."""
import os,sys,collections,math,random
import numpy as np
P=os.path.dirname(os.path.abspath(__file__))+"/../recut/"
rd=lambda f:[x for l in open(f,encoding="utf-8") if (x:=l.split())]
def halves(L):
    H=[[],[]];n=0
    for l in L: H[(n//500)%2].append(l); n+=len(l)
    return H
def ps(L,f,g): return [(f(a),g(b)) for x in L for a,b in zip(x,x[1:]) if a and b]
def gain(L,f,g):
    """bits saved about g(next) by knowing f(word); and how often the commonest guess is right without / with it; and uncertainty of g"""
    o=[]
    for A,B in(halves(L),halves(L)[::-1]):
        a,b=ps(A,f,g),ps(B,f,g); u=collections.Counter(y for _,y in a); n=len(a); K=len(u)+1; c=collections.defaultdict(collections.Counter)
        for x,y in a: c[x][y]+=1
        h0=h1=r0=r1=0; top=u.most_common(1)[0][0]
        for x,y in b:
            p0=(u[y]+.5)/(n+.5*K); m=sum(c[x].values()); lam=8; p1=(c[x][y]+lam*p0)/(m+lam); h0-=math.log2(p0); h1-=math.log2(p1); r0+=y==top; r1+=(c[x].most_common(1)[0][0] if m else top)==y
        k=len(b); o.append((h0/k,(h0-h1)/k,100*r0/k,100*r1/k))
    return np.mean(o,0)
def mi(p):
    n=len(p); c=collections.Counter(p); a=collections.Counter(x for x,_ in p); b=collections.Counter(y for _,y in p); return sum(v/n*math.log2(v*n/(a[x]*b[y])) for (x,y),v in c.items())
def tie(L,f,g,k=20):
    """shared information between f(word) and g(next word), less what luck gives (partners shuffled)"""
    p=ps(L,f,g); y=[b for _,b in p]; r=random.Random(1); s=[]
    for _ in range(k): r.shuffle(y); s.append(mi([(a,b) for (a,_),b in zip(p,y)]))
    return mi(p)-np.mean(s)
def ent(L,g): c=collections.Counter(g(w) for x in L for w in x[1:]); n=sum(c.values()); return -sum(v/n*math.log2(v/n) for v in c.values())
T={"Voynich ZL 2+3":"texts/voynich_ZL_23","Voynich IT 2+3":"texts/voynich_IT_23","Voynich ZL 1":"texts/voynich_ZL_1","Voynich IT 1":"texts/voynich_IT_1","Latin herbal":"texts/latin_clean","Italian":"texts/italian_clean","Spanish":"texts/spanish_clean","German":"texts/german_clean","Paris French":"texts3/Paris_fr."}
T={n:rd(P+f+".txt") for n,f in T.items()}
print("LAST SIGNS of a word and FIRST SIGNS of the next: how much one tells about the other")
for n,L in T.items():
    h,_,r0,r1=gain(L,lambda w:w[-1:],lambda w:w[:1]); o=[]
    for e in(1,2): t=tie(L,lambda w:w[-e:],lambda w:w[:e]); a,b=ent(L,lambda w:w[:e]),ent([x[::-1] for x in L],lambda w:w[-e:]); o.append(f"{e} sign(s): {t:.3f} bits = {100*t/a:.0f}% of the next start, {100*t/b:.0f}% of the ending")
    print(f"{n:16s} "+" | ".join(o)+f" | guessing the next first sign: {r0:.0f}% -> {r1:.0f}% right")
print("\nVoynich, join left after dropping things (1 sign / 2 signs, bits)")
def app(L,f): return [y for x in L if len(y:=[v for w in x if (v:=f(w))])>1]
D={"nothing dropped":lambda w:w,"q dropped at the start":lambda w:w[1:] if w[0]=="q" else w,"qo/o dropped at the start":lambda w:w[2:] if w[:2]=="qo" else w[1:] if w[0]=="o" else w,"first sign dropped":lambda w:w[1:],"first two dropped":lambda w:w[2:],"y dropped at the end":lambda w:w[:-1] if w[-1]=="y" else w,"last sign dropped":lambda w:w[:-1],"last two dropped":lambda w:w[:-2]}
for n in list(T)[:4]:
    for d,f in D.items(): L=app(T[n],f); print(f"{n:16s} {d:28s} {tie(L,lambda w:w[-1:],lambda w:w[:1]):.3f} / {tie(L,lambda w:w[-2:],lambda w:w[:2]):.3f} | word kinds {len({w for x in L for w in x})}")
print("\nstrongest joins, Voynich ZL 2+3: seen / expected")
for n in("Voynich ZL 2+3","Voynich ZL 1"):
    p=ps(T[n],lambda w:w[-1:],lambda w:w[:1]); c=collections.Counter(p); a=collections.Counter(x for x,_ in p); b=collections.Counter(y for _,y in p); N=len(p)
    print(n,", ".join(f"{x}|{y} {v}/{a[x]*b[y]/N:.0f}" for (x,y),v in sorted(c.items(),key=lambda z:-abs(z[1]-a[z[0][0]]*b[z[0][1]]/N))[:18]))
