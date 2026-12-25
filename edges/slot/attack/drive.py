import sys,os;sys.path.insert(0,sys.argv[1])
from practice import *
def go(a):
    kind,t,s=a;voy=False
    if kind in("A","B"): E=lay(disguise(BOOKS[t](),kind,s))
    elif kind in("trim","mid"):
        X=[e for e in BOOKS[t]() if 14<=len(e)<=115]
        def f(e):
            c=min(6,(len(e)-9)//2); 
            if c<1: return e
            if kind=="trim": return e[c:-c]
            m=len(e)//2; return e[:m-c]+e[m+c:]
        E=lay2([f(e) for e in X])
    else:
        voy=True; base=pour(tokens(f"recut/texts/seam_ZL_23_{s+1}.txt")); r=random.Random(s); test=TESTS[t]
        V=[w for p,q,L in base for l in L for w in l if test(w)]; O=[]
        q=.8
        for p,sh,L in base:
            L=[list(l) for l in L]; I=[(i,j) for i,l in enumerate(L) for j in range(1,len(l)-1)]
            if I and r.random()<q:
                i,j=I[min(len(I)-1,max(0,int(len(I)*r.gauss(.6,.15))))]; L[i][j]=r.choice(V)
            O.append((p,sh,L))
        E=O
    r=run(E,voy,K=300,seed=s); return a,r
TESTS={"ends -aiin":lambda w:w.endswith("aiin"),"ends -al":lambda w:w.endswith("al"),"starts da":lambda w:w.startswith("da"),"ends -ody":lambda w:w.endswith("ody"),"ends -ain":lambda w:w.endswith("ain"),"starts ot":lambda w:w.startswith("ot")}
def lay2(X):
    n=min(285,len(X));X=X[:n];g=max(6,round(n/12));return [(i*g//n,(i*g//n)*6//g,[e[j:j+11] for j in range(0,len(e),11)]) for i,e in enumerate(X)]
if __name__=="__main__":
    w=sys.argv[2]
    J={"seeds":[(k,t,s) for k in "AB" for s in(1,2,3) for t in TEN],"trim":[(k,t,0) for k in("trim","mid") for t in TEN],"plant":[("plant",t,s) for t in TESTS for s in range(4)]}[w]
    G={}
    with Pool(2) as P:
        for a,r in P.imap(go,J):
            k=(a[0],a[2]) if w=="seeds" else a[:1] if w=="trim" else a[:2]
            G.setdefault(k,[]).append(r["p"]<.05);print(a,r["n"],"z %.1f p %.3f"%(r["z"],r["p"]),r["chosen"][:2],r["top"][0],flush=True)
    for k,v in G.items():print("==",k,sum(v),"of",len(v))
