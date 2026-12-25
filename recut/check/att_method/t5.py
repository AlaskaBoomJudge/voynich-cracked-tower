from costlib import *; from t2 import abbr,rebreak
from clean import byn
import math
def lev(a,b):
    p=list(range(len(b)+1))
    for i,x in enumerate(a,1):
        q=[i]
        for j,y in enumerate(b,1): q.append(min(p[j]+1,q[-1]+1,p[j-1]+(x!=y)))
        p=q
    return p[-1]
def swap(L,seed,e,B=1000,far=0):
    """project swap; far = only trade places when the two words differ by at least that many signs. Returns text, share changed, mean bits needed to name the new word inside its group"""
    r=random.Random(seed); O=[list(x) for x in L]; st=0; ch=0; inf=0.
    while st<len(L):
        n=0; en=st
        while en<len(L) and n<B: n+=len(L[en]); en+=1
        g=collections.defaultdict(list)
        for i in range(st,en):
            for j,w in enumerate(L[i]): g[0 if j==0 else 2 if j==len(L[i])-1 else 1,w[:e],w[-e:],min(len(w),e)].append((i,j))
        for p in g.values():
            if far:
                q=p[:]; r.shuffle(q)
                for x,y in zip(q[::2],q[1::2]):
                    if lev(L[x[0]][x[1]],L[y[0]][y[1]])>=far: O[x[0]][x[1]],O[y[0]][y[1]]=L[y[0]][y[1]],L[x[0]][x[1]]
            else:
                q=p[:]; r.shuffle(q)
                for (i,j),(a,b) in zip(p,q): O[i][j]=L[a][b]
            c=collections.Counter(L[i][j] for i,j in p); m=len(p)
            for i,j in p:
                if O[i][j]!=L[i][j]: ch+=1; inf-=math.log2(c[L[i][j]]/m)
        st=en
    return O,ch/sum(map(len,L)),inf/max(ch,1)
sc=lambda i:[(k//8,w) for k,w in enumerate([w for _,x in __import__('voyrun').made(f"data__controls__selfcitation__selfcite_seed{i}.txt",N) for w in x])]
mess=lambda h,k:bare(rebreak(abbr(latin(h,26000),k,"habits",.1),k,.1,.05))[:N]
v4=bare(cat(P4))[:N]; Lh=HID["latin"]
T={"Voynich ZL 23":VS["ZL","23"][:N],"Voynich IT 23":VS["IT","23"][:N],"self-copying 1":sc(1),"self-copying 2":sc(2),"V4135":v4,"V4135 true page order":bare(cat(byn))[:N],"Brussels":bare(real("Brussels"))[:N],"Vienna 2875":bare(real("Vienna 2875"))[:N],"F065":bare(real("F065"))[:N],"Egerton":latin(Lh[0]),"Scot":latin(Lh[1]),"Torrella":latin(Lh[3]),"Bacon":latin(Lh[4])}
for h,n in((Lh[0],"Egerton"),(Lh[3],"Torrella"),(Lh[4],"Bacon")): T["messy "+n]=mess(h,1)
for n in("Voynich ZL 23","Voynich IT 23","V4135","Torrella","Bacon","Brussels"):
    for k in(21,22): T[f"seam of {n}, {k}"]=seam(T[n],k)
J=Job("t5"); C={}; KEY={"Voynich ZL 23","V4135","Torrella","Brussels"}
for f,s in T.items():
    L=lines_(s); J.fam(f,L); J.put(f,("t",0,0),L); NU=pshuf(L,1,250); J.put(f,("n",0,0),NU)
    for e,ks in((1,(5,6)),(2,(5,6,7))):
        for k in ks:
            for nm,X,B,far in(("t",L,1000,0),("n",NU,1000,0),("far",L,1000,3))+((("b250",L,250,0),) if f in KEY else ()):
                if "seam of" in f and nm=="far": continue
                x,c,i=swap(X,k,e,B,far); C[f,nm,e,k]=(c,i); J.put(f,(nm,e,k),x)
R=J.run(2)
print("bits lost per changed word (share of words changed; bits needed to name a word inside its swap group). null = words first shuffled inside 250-word blocks, so the true answer is 0; far = only words differing by 3 signs or more trade places; b250 = swaps inside 250 words")
for f in T:
    o=[]
    for e,ks in((1,(5,6)),(2,(5,6,7))):
        for nm in("t","n","far","b250"):
            if (f,nm,e,5) not in C: continue
            b=R[(f,"n" if nm=="n" else "t",0,0)]; 
            if C[f,nm,e,5][0]<.002: o.append(f"{nm}{e} too few"); continue
            v=[(R[f,nm,e,k][0]-b[0])/b[1]/C[f,nm,e,k][0] for k in ks]; o.append(f"{ {'t':'','n':'null ','far':'far ','b250':'b250 '}[nm]}{e}: {np.mean(v):.3f} ({100*C[f,nm,e,5][0]:.0f}%, {C[f,nm,e,5][1]:.1f}b)")
    print(f"{f:28s} "+" | ".join(o),flush=True)
