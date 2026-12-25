"""Presets, from ordinary descriptions of the strokes, not from the pair table:
shape: a sign built on a c-curve (y d o s e g a C S c) or on a straight/i stroke or gallows (n r l m i k t p f q).  vowels: a o y e (usual guess); variant a o e."""
from lib import *
from practice import UN
CUR=set("ydosegaCSc");V1=set("aoye");V2=set("aoe")
def E_line(P,A,B):
    c=Counter()
    for q in P:
        for l in q:
            w=l[0];n=len(w)
            for i in range(n):
                for j in range(n):
                    if i!=j: c[(w[i][-1],w[j][0])]+=1/n
    return np.array([[c[(x,y)] for y in B] for x in A])
def two(T,a,b): return np.array([[T[np.ix_(a==i,b==j)].sum() for j in(1,0)] for i in(1,0)])
def lift(T,E,a,b):
    "same-class pairs seen / expected (curve+curve and line+line)"
    O=two(T,a,b);X=two(E,a,b);return O[0,0]/X[0,0],O[1,1]/X[1,1]
def relabel(T,a,b):
    n,m=T.shape;ka,kb=int(a.sum()),int(b.sum());full=mi(T)
    f=lambda a,b:mi(two(T,a,b))/full
    s=f(a,b);B=[np.isin(range(m),c).astype(int) for c in itertools.combinations(range(m),kb)];A=[np.isin(range(n),c).astype(int) for c in itertools.combinations(range(n),ka)]
    al=[(x,y) for x in A for y in B]
    if len(al)>4000: al=[al[i] for i in R.choice(len(al),4000,replace=False)]
    v=np.array([f(x,y) for x,y in al]);return s,(1+(v>=s-1e-12).sum())/(1+len(v)),v.mean()
print("text class | ends in, starts in | share of tie explained by the preset split, chance p over relabelings, mean relabeling | in-in seen/expected (line-order expected), out-out")
D=[(t+h,voy(f,h)) for t,f in VO for h in "123"]
for n,P in D+[(k,UN[k]) for k in("Vergil","Macer","Ovid","Aegidius")]:
    T,A,B=tab(pairs(P));E=E_line(P,A,B)
    for cn,C in((("curve",CUR),("vowel aoye",V1),("vowel aoe",V2)) if n[:2] in("ZL","IT") else (("true vowel",set("aeiou")),)):
        for tag,Bk in(("",B),(" no q",[x for x in B if x!="q"])) if cn!="true vowel" else (("",B),):
            j=[B.index(x) for x in Bk];t=T[:,j];e=E[:,j];a=np.array([x in C for x in A],int);b=np.array([x in C for x in Bk],int)
            if not 0<a.sum()<len(a): print(n,cn,"no ends");continue
            s,p,m=relabel(t,a,b);l=lift(t,exp(t),a,b);k=lift(t,e,a,b)
            print(f"{n:9s}{cn+tag:16s}| {''.join(x for x in A if x in C)} , {''.join(x for x in Bk if x in C)} | {s:.2f} p {p:.3f} ({m:.2f}) best possible {share(t):.2f} | {l[0]:.2f} ({k[0]:.2f}) {l[1]:.2f} ({k[1]:.2f})",flush=True)
print("pairs furthest from expected (page/line-order expected; |z| top 14): seen/expected, V=both vowels aoye, c=both curve, x=curve+line, i=both line")
for n,P in D[:3]:
    T,A,B=tab(pairs(P));E=E_line(P,A,B);z=(T-E)/np.sqrt(E+1e-9);o=np.argsort(-abs(z).ravel())[:14]
    print(n," ".join(f"{A[i//len(B)]}>{B[i%len(B)]}:{(T/E).ravel()[i]:.2f}{'V' if A[i//len(B)] in V1 and B[i%len(B)] in V1 else ''}{'xci'[1 if A[i//len(B)] in CUR and B[i%len(B)] in CUR else 2 if A[i//len(B)] not in CUR and B[i%len(B)] not in CUR else 0]}" for i in o))
    i=[A.index(x) for x in A if x in "yo"];print("   rows, vowel starts:"," | ".join(f"{A[k]}: "+" ".join(f"{y}{T[k,B.index(y)]/E[k,B.index(y)]:.2f}" for y in B) for k in range(len(A))))
print("same table in real verse, true vowels, in-in seen/expected by end vowel")
