"""Practice: can text give back a known order?"""
from lib import *; from pathlib import Path; from concurrent.futures import ProcessPoolExecutor
sys.path[:0]=["battle","copying","src"]
G=groups(); SH={g:[[ [len(l) for l in L] for _,L in p] for p in s.values()] for g,s in G.items()}
def book(name):
    if name=="copied text (Timm)":
        import controls as K; return [w for l in K.self_citation(1) for w in l]
    t=Path(f"data/raw/medieval_books/{name}.txt").read_text(encoding="utf8",errors="ignore").lower(); return re.findall(r"[^\W\d_]+",t)
def cut(W,shape,start):
    i=start;o=[]
    for s in shape:
        S=[]
        for p in s:
            P=[]
            for n in p: P.append(W[i:i+n]); i+=n
            S.append(P)
        o.append(S)
    return o if i<=len(W) else None
def go(a):
    name,g,k=a; W=book(name); need=sum(n for s in SH[g] for p in s for n in p)
    if len(W)<need: return None
    r=random.Random(f"{name}{g}{k}"); s=cut(W,SH[g],r.randrange(len(W)-need+1)); n=len(s); true=list(range(n)); o={}; R=r.sample(true,n); s2=[s[i] for i in R]
    for kind in("words","pairs","threes"):
        f=lambda q:matrix([[l for p in x for j,l in enumerate(p) if q is None or j%2==q] for x in s2],kind)
        A,B,C=f(None),f(0),f(1)
        for sn,so in(("path",path),("main line",line1)):
            a_=[R[i] for i in so(A)]; b_=so(B); c_=so(C); o[kind,sn]=(tau(a_,true),near(a_,true),tau(b_,c_),near(b_,c_))
    return name,g,o
if __name__=="__main__":
    names=["copied text (Timm)"]+sorted(p.stem for p in Path("data/raw/medieval_books").glob("*.txt") if p.stat().st_size>150000)
    jobs=[(n,g,k) for n in names for g in SH for k in range(int(sys.argv[1]))]
    with ProcessPoolExecutor(5) as p: R=[x for x in p.map(go,jobs) if x]
    import pickle; pickle.dump(R,open("order/books.pkl","wb"))
    r=random.Random(1); print("sheets per group",{g:len(s) for g,s in SH.items()})
    for g,s in SH.items():
        n=len(s); z=[(r.sample(range(n),n),list(range(n))) for _ in range(4000)]; print(f"\n{g}: {n} sheets. By chance: tau {np.mean([tau(*x) for x in z]):.2f}, neighbors {np.mean([near(*x) for x in z]):.2f}")
        for m in R[0][2]:
            for lab,f in(("normal books",lambda x:x!="copied text (Timm)"),("copied text",lambda x:x=="copied text (Timm)")):
                q=np.array([x[2][m] for x in R if x[1]==g and f(x[0])]); 
                if len(q): print(f"   {m[0]:7s}{m[1]:10s}{lab:13s} true order: tau {q[:,0].mean():.2f} neighbors {q[:,1].mean():.2f} | halves agree: tau {q[:,2].mean():.2f} neighbors {q[:,3].mean():.2f} | link {np.corrcoef(q[:,0],q[:,2])[0,1]:.2f}  n {len(q)}")
