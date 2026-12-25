from dress import *
# real letters
r=random.Random(5); T={}
def tok(L,f): return [[f(w) for w in x] for x in L]
def ins(w,i,s): return w[:i]+s+w[i:]
VO=set("aeiouy")
def S3(w):
    if len(w)<3: return w
    k=r.randrange(3); i=r.randrange(1,len(w)-1); return w if k==0 else ins(w,1,w[1]) if k==1 else ins(w,len(w)//2,"Q")
def S6(w):
    if len(w)<3: return w
    k=r.randrange(6); return [w,ins(w,1,w[1]),ins(w,len(w)//2,"Q"),ins(w,1,"W"),ins(w,len(w)-1,"Q"),w[0]+"W"+w[1:-1]+"Q"+w[-1]][k]
def E3(w): return [w,"W"+w,w+"Q"][r.randrange(3)]
def AB(w):
    k=r.randrange(3)
    if len(w)<4 or k==0: return w
    return w[0]+"".join(c for c in w[1:-1] if c not in VO)+w[-1] if k==1 else w[:2]+"~"
def ABc(w): return w if len(w)<4 else w[0]+"".join(c for c in w[1:-1] if c not in VO)[:2]+w[-1]
S="abcdefghijklmnop"
def V(L,k,cut=False):
    al=sorted({c for w in flat(L) for c in w}); q=[a+b for a in S for b in S]; r.shuffle(q); m={c:q[i*k:i*k+k] for i,c in enumerate(al)}
    O=[["".join(r.choice(m[c]) for c in w) for w in x] for x in L]
    if not cut: return O
    s="".join(flat(O)); o=[]; i=0
    while i<len(s): j=i+r.randrange(3,8); o.append(s[i:j]); i=j
    return eights(o[:21700])
for n,L in (("egerton",T4("latin_herbarium_egerto")),("german112",T4("F112_lives_of_the_Fathers_German"))):
    T[n+"_S3"]=tok(L,S3); T[n+"_E3"]=tok(L,E3); T[n+"_AB"]=tok(L,AB); T[n+"_ABc"]=tok(L,ABc); T[n+"_V1"]=V(L,1); T[n+"_V3"]=V(L,3); T[n+"_V3b"]=V(L,3,True)

V=T4("Voynich_ZL_23")
def strict(src,V,seed):
    r=random.Random(seed); c=collections.Counter(flat(V)); ty=[w for w,_ in c.most_common()]; b=[]
    for i in range(0,len(ty),8): x=ty[i:i+8]; r.shuffle(x); b+=x
    s=[w for w,_ in collections.Counter(src).most_common()]; have=set(b); long=[w for w in ty if len(w)>2]; inn=list("eioadklCSy")
    while len(b)<len(s):
        w=r.choice(long); i=r.randrange(1,len(w)-1); z=w[:i]+r.choice(inn)+w[i:]
        if z not in have: have.add(z); b.append(z)
    m=dict(zip(s,b)); return like([m[w] for w in src],V)
X={}
for n in("vienna4135","torrella","dutch"):
    for k in(1,2,3): X[f"{n}_T1x{k}"]=strict(flat(T4(SRC[n]))[:21700],V,k)
measure(X,"X"); measure(T,"C")
r=random.Random(9)
def loose(w):
    o=""
    for c in w:
        if c in "kt": c=r.choice("kt")
        elif c in "CS": c=r.choice("CS")
        elif c in "ao": c=r.choice("ao")
        o+=c*(1+(c in "ei" and r.random()<.35))
    return o
P=[[loose(w) for w in x] for x in rmap(flat(T4(SRC["egerton"]))[:21700],V,1)]
os.makedirs(W+"search",exist_ok=True); open(W+"search/planted_egerton.txt","w",encoding="utf-8",newline="\n").write("\n".join(" ".join(x) for x in P)); open(W+"search/dressed_egerton_unspoiled.txt","w",encoding="utf-8",newline="\n").write("\n".join(" ".join(x) for x in rmap(flat(T4(SRC["egerton"]))[:21700],V,1)))
