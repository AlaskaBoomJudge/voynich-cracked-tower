"""Where does the pattern live? Split the colour differences between words by level (nested variance parts, each beyond what the level below gives by luck).
Also with whole-spelling-free of A/B. Rivals poured into the same pages."""
from dig import *
def comp(x,labs):
    """x words*3; labs list of label arrays from widest to narrowest (nested). Returns share of total per level + leftover, method of moments, no luck included"""
    n=len(x); tot=((x-x.mean(0))**2).sum()/(n-1); L=[np.zeros(n,int)]+[np.unique([f"{a}" for a in l],return_inverse=True)[1] for l in labs]+[np.arange(n)]
    SS=[];df=[];cn=[]
    def mean(l): c=np.bincount(l); return np.stack([np.bincount(l,x[:,j])/c for j in range(3)],1)[l],c
    M=[mean(l) for l in L]
    k=len(L); 
    for i in range(1,k): SS.append(((M[i][0]-M[i-1][0])**2).sum()); df.append(len(M[i][1])-len(M[i-1][1]))
    # coefficients: E SS_i = sum_{j>=i} s_j * (sum over groups j: n_j^2 (1/n_in_i - 1/n_in_{i-1}))
    A=np.zeros((k-1,k-1))
    for i in range(1,k):
        for j in range(i,k):
            cj=M[j][1]; first=np.zeros(len(cj),int); first[L[j]]=np.arange(n)
            A[i-1,j-1]=(cj**2*(1/M[i][1][L[i][first]]-1/M[i-1][1][L[i-1][first]])).sum()
    s=np.linalg.solve(A,np.array(SS)); return s/s.sum()
def labs(P):
    a=[[],[],[],[],[]]; par=0; 
    for n,L in P:
        m=meta.get(n,{}); par+=1
        for i,(q,top,end) in enumerate(L):
            if top: par+=1
            lang=m.get("L","?"); sh=m.get("Q","?")+m.get("B","?")
            for w in q:
                for z,v in zip(a,(lang,lang+sh,lang+sh+n,lang+sh+n+str(par),lang+sh+n+str(par)+"_"+str(i))): z.append(v)
    return a
P=[p for p in PG if meta.get(p[0],{}).get("L") in("A","B")]
def test(name,Q,c):
    x=np.array([c[w] for _,L in Q for l in L for w in l[0]],float); s=comp(x,labs(Q)); print(f"{name:26s}"+" ".join(f"{100*v:8.1f}" for v in s),flush=True); return s
if __name__=="__main__":
    print(" "*26+" ".join(f"{t:>8s}" for t in("A or B","sheet","page","paragr.","line","word")))
    R={"Voynich":test("Voynich",P,cv)}
    x=[w for _,L in P for l in L for w in l[0]]; test("  shuffled book",pour(P,[x[i] for i in rng.permutation(len(x))]),cv)
    A=[p for p in P if meta[p[0]]["L"]=="A"]; B=[p for p in P if meta[p[0]]["L"]=="B"]
    test("  A pages only",A,cv); test("  B pages only",B,cv)
    for n,f in(("Join-only look-alike","seam_ZL_23_1"),("Copying machine","selfcopy_1"),("Naibbe cipher","naibbe"),("Latin herbal","latin_clean"),("Italian","italian_clean"),("German","german_clean"),("Spanish","spanish_clean")):
        s=[join(z) for z in rd(f"recut/texts/{f}.txt")]; test(n,pour(P,s),colours(s)[0])
