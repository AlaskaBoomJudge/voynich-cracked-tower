from lib import *
from a2 import free
pl=lambda x:x["i"]+1==x["n"]-1
S2=lambda x:(x["pg"],x["b"][:2],pl(x))
C={"start1":CT["start1"],"start1 + exact place":CT["start1+exact place"],"start1 + 5-line blocks":CT["start1+near lines"],"start1 + length":CT["start1+length"],"start1 + first word's start":CT["start1+first word's start"],
"start2":S2,"start2 + exact place":lambda x:S2(x)+(min(x["i"],3),min(x["n"]-x["i"],4)),"start2 + 5-line blocks":lambda x:S2(x)+(x["ln"]//5,),"start2 + length":lambda x:S2(x)+(min(len(x["b"]),7),),"start2 + first word's start":lambda x:S2(x)+(x["a"][:1],),"start2 + first word's kind (qo/ch,sh/other)":lambda x:S2(x)+("q" if x["a"][0]=="q" else "c" if x["a"][0] in "CSKTPF" else "o",),"start2 + first word's length":lambda x:S2(x)+(min(len(x["a"]),6),),"start3":CT["start3"],"start3 + length":lambda x:CT["start3"](x)+(min(len(x["b"]),7),)}
def near(a,b): # equal or one edit apart
    if a==b: return True
    if abs(len(a)-len(b))>1: return False
    i=0
    while i<min(len(a),len(b)) and a[i]==b[i]: i+=1
    return a[i+1:]==b[i+1:] or a[i:]==b[i+1:] or a[i+1:]==b[i:]
print("CONTROLS: same | different ; chance that a trade changes the ending")
for n in("Voynich","A","B","IT2a","skribe","Naibbe","Latin herbal"):
    T=load(n); P=pairs(T); t,a,b=code(P,last(2)); pg=ids(x["pg"] for x in P); print(n)
    for c,f in C.items(): g=ids(map(f,P)); print(f"   {c:46s} {show(core(t,a,b,g,pg))}  free {free(b,g):.2f}",flush=True)
print("\nFILTERS on the Voynich, strict control")
raw=lambda join:None
def comma(mode):
    d={}
    for l in open("data/raw/zl/ZL3b-n.txt",encoding="utf8",errors="replace"):
        m=re.match(r"<(f\w+)\.(\w+),.(\w+)>\s*(.*)",l)
        if not m or m[3][0]!="P": continue
        t=re.sub(r"\[([^:\]]*):[^\]]*\]",r"\1",re.sub(r"<[^>]*>","",m[4].replace("<->","."))); t=re.sub(r"[{}']","",re.sub(r"@\d+;","?",t)); t=t.replace(",","" if mode=="join" else "|")
        for p in t.split("|"):
            w=[one(x) for x in re.split(r"[.\s]+",p) if x]
            if w: d.setdefault(m[1],[]).append(w)
    return list(d.items())
c1=Counter(w for _,L in V for l in L for w in l); top=lambda k:{w for w,_ in c1.most_common(k)}; t10,t50,t100=top(10),top(50),top(100)
F=[("all",V,None),("doubtful spaces joined",comma("join"),None),("cut at doubtful spaces",comma("cut"),None),("cut at drawings",voy("ZL",True),None),("no near-twin neighbors",V,lambda x:not near(x["a"],x["b"])),("no first paragraph line on page",V,lambda x:x["ln"]>0),("both 3+ signs",V,lambda x:min(len(x["a"]),len(x["b"]))>2),("both 4+, no near twins",V,lambda x:min(len(x["a"]),len(x["b"]))>3 and not near(x["a"],x["b"])),("neither in 10 commonest",V,lambda x:x["a"] not in t10 and x["b"] not in t10),("neither in 50 commonest",V,lambda x:x["a"] not in t50 and x["b"] not in t50),("neither in 100 commonest",V,lambda x:x["a"] not in t100 and x["b"] not in t100),("both in 100 commonest",V,lambda x:x["a"] in t100 and x["b"] in t100)]
for lab,T,f in F: print(f"   {lab:34s} pairs {len(pairs(T,1,f)):6d} normal {show(score(T,keep=f))} | strict {show(score(T,ctrl='start2',keep=f))}",flush=True)
print("   random same-size cuts of all pairs, strict:")
for sz in(20000,12000):
    r=random.Random(1); p=sz/len(pairs(V)); z=[score(V,ctrl="start2",keep=lambda x:r.random()<p) for _ in range(4)]; print(f"     about {sz}: "+" ".join("%.1f"%q["diff"] for q in z))
print("\nWHICH PAIRS CARRY IT (learned on half, paid on other half; part of the score, different endings)")
for n in("Voynich","B","A","IT2a"):
    for c in("start1","start2"):
        P=pairs(load(n)); t,a,b=code(P,last(2)); g=ids(map(C[c],P)); pg=ids(x["pg"] for x in P); rng=np.random.default_rng(5); N=pg.max()+1; K=26; f=lambda b:np.bincount(pg*K*K+a*K+b,minlength=N*K*K).reshape(N,K,K).astype(np.float32); O=f(b); X=sum(f(shuffle(b,g,rng)) for _ in range(40))/40; W=np.zeros((K,K))
        for _ in range(20):
            o=rng.permutation(N)
            for tr,te in((o[:N//2],o[N//2:]),(o[N//2:],o[:N//2])): W+=np.log2((O[tr].sum(0)+2)/(X[tr].sum(0)+2))*(O[te].sum(0)-X[te].sum(0))/20
        W*=1000/len(b); q=[(W[i,j],i,j) for i in range(26) for j in range(26) if i!=j]; q.sort(reverse=True); tt=t+["rest"]; o,x=O.sum(0),X.sum(0)
        print(f"   {n} {c}: sum {sum(z for z,_,_ in q):.1f}; "+", ".join(f"-{tt[i]} -{tt[j]} {z:+.2f} ({o[i,j]:.0f} v {x[i,j]:.0f})" for z,i,j in q[:12]),flush=True)
        r=sorted(((sum(W[i,j] for j in range(26) if j!=i),tt[i]) for i in range(26)),reverse=True)[:5]; s=sorted(((sum(W[i,j] for i in range(26) if j!=i),tt[j]) for j in range(26)),reverse=True)[:5]; print("       by first ending: "+", ".join(f"-{e} {z:.1f}" for z,e in r)+" | by second: "+", ".join(f"-{e} {z:.1f}" for z,e in s))
