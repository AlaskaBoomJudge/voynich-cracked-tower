from lib import *
from books import BOOKS
LAY=[(p,s,[len(l) for l in L]) for p,s,L in voynich(ZL)]   # layout only
def pour(words,start=0):
    """fill a stream of words into the Voynich's star-page layout"""
    k=start;E=[]
    for p,s,L in LAY:
        e=[]
        for n in L: e.append([words[(k+i)%len(words)] for i in range(n)]);k+=n
        E.append((p,s,e))
    return E
def lay(entries,maxn=285,wrap=11,per=12):
    X=[e for e in entries if 14<=len(e)<=115][:maxn]; n=len(X); npg=max(6,round(n/per)); E=[]
    for i,e in enumerate(X):
        pg=i*npg//n; E.append((pg,pg*6//npg,[e[j:j+wrap] for j in range(0,len(e),wrap)]))
    return E
def tokens(f): return [norm(w) for w in open(R+f,encoding="utf8").read().split()]
def chain(seed):
    """word-to-word chain within lines, trained on scribe 2 and 3 text OUTSIDE the star section; line starts and ends learned"""
    r=random.Random(seed); G={}
    for f in[ZL]:
        for p,s,L in voynich(f,lambda h:("$H=2" in h or "$H=3" in h) and "$I=S" not in h,None):
            for l in L:
                w=["^"]+[x for x in l if x]
                for a,b in zip(w,w[1:]): G.setdefault(a,[]).append(b)
                for a in w[1:]: G.setdefault("*",[]).append(a)
    E=[]
    for p,s,L in LAY:
        e=[]
        for n in L:
            l=[];a="^"
            for _ in range(n): a=r.choice(G.get(a) or G["*"]) if r.random()<.9 else r.choice(G["*"]); l.append(a)
            e.append(l)
        E.append((p,s,e))
    return E
def plant(E,q,b,seed,place=.6):
    """8-word family sharing an ending never used otherwise; one per entry in share q, and by accident b per entry"""
    r=random.Random(seed); fam=[x+"aZ" for x in("k","ok","qok","t","ot","d","od","l")]; O=[]
    for p,s,L in E:
        L=[list(l) for l in L]; inner=[(i,j) for i,l in enumerate(L) for j in range(1,len(l)-1)]
        if inner:
            if r.random()<q:
                t=min(len(inner)-1,max(0,int(len(inner)*r.gauss(place,.15)))); i,j=inner[t]; L[i][j]=r.choice(fam)
            for i,j in inner:
                if r.random()<b/len(inner): L[i][j]=r.choice(fam)
        O.append((p,s,L))
    return O
def disguise(entries,kind,seed=0):
    r=random.Random(seed); D={}; al="oqydlrsktCSaein"
    def f(w):
        if kind=="A": return r.choice(["",'Q',"Y"])+w
        if w not in D: D[w]=["".join(r.choice(al) for _ in range(r.randint(3,6))) for _ in range(3)]
        return r.choice(D[w])
    return [[f(w) for w in e] for e in entries]
