"""Isometry, isomorphism and isotropy of small word maps (100 commonest words, 25 directions, 20,000 words of text each). Each text also against itself (odd and even blocks) as the noise limit."""
from embmatch import *
from voyrun import vtext,made
from loose import split
from scipy.sparse.csgraph import minimum_spanning_tree
def D_(X): Z=X/np.linalg.norm(X,axis=1,keepdims=True); return np.sqrt(np.maximum(2-2*Z@Z.T,0))
def spec(X,k=10):
    D=D_(X); np.fill_diagonal(D,9); A=np.zeros_like(D); nb=np.argsort(D,1)[:,:k]; A[np.arange(len(D))[:,None],nb]=1; A=np.maximum(A,A.T); return np.sort(np.linalg.eigvalsh(np.diag(A.sum(1))-A))[::-1]
def eig(a,b): 
    f=lambda x:int(np.searchsorted(np.cumsum(x)/x.sum(),.9))+1; k=min(f(a),f(b)); return ((a[:k]-b[:k])**2).mean()
def tree(X): t=minimum_spanning_tree(D_(X)+1e-9).toarray(); return np.sort(t[t>0])
def round_(X): X=X-X.mean(0); w=np.linalg.eigvalsh(X.T@X); return (w.sum()**2/(w**2).sum())/len(w)
if __name__=="__main__":
    C=lambda b,n=20000:cut(b,n); T={"Columella (Latin)":C(P("columella*.tess")),"Celsus (Latin)":C(P("celsus*.tess")),"Livy (Latin)":C(P("exam/livy*part.1*.tess")),**{l+" gospels":gospel(l,20000) for l in("Latin","Italian","Spanish","German","English","Hungarian","Turkish","Hebrew","Korean")},"Columella, 2 spellings":split(C(P("columella*.tess")),300,2),"Columella, 3 spellings":split(C(P("columella*.tess")),300,3),"Voynich ZL":vtext("ZL","23"),"Voynich IT":vtext("IT","23"),**{f"seam book {i}":vtext("ZL","23",i) for i in(1,2)},"self-copying":made("data__controls__selfcitation__selfcite_seed1.txt",20000),"Naibbe cipher":made("data__controls__naibbe__greshko_nathist_output_ciphertext.txt",20000),"Columella shuffled":shuf(C(P("columella*.tess"))),"Voynich shuffled":shuf(vtext("ZL","23"))}
    E={k:emb(s,100,25)[1] for k,s in T.items()}; Sx={k:spec(X) for k,X in E.items()}; Tr={k:tree(X) for k,X in E.items()}; real=[k for k in T if "gospels" in k or "(Latin)" in k]
    print("text | own halves: same distances r | isotropy (1 = round) | network shape: difference from the real languages (median; lowest) | clustering: difference (median)")
    for k,s in T.items():
        A,B=halves(s,500); a,b=S(A,100),S(B,100); _,x=emb(A,100,25); _,y=emb(B,100,25); bi={w:i for i,w in enumerate(b.names)}; sh=[(i,bi[w]) for i,w in enumerate(a.names) if w in bi]; i,j=map(list,zip(*sh)); o=np.triu_indices(len(sh),1); r=np.corrcoef(D_(x)[np.ix_(i,i)][o],D_(y)[np.ix_(j,j)][o])[0,1]
        e=[eig(Sx[k],Sx[q]) for q in real if q!=k]; t=[np.abs(Tr[k]-Tr[q]).mean() for q in real if q!=k]; print(f"{k:26s} {r:.2f} | {round_(E[k]):.2f} | {np.median(e):6.1f} {min(e):6.1f} | {np.median(t):.3f}",flush=True)
    print("\nsame distances between languages, right pairing known (r; wrong pairing about 0)")
    for l in("Latin","Italian","German"):
        go={(w,w) for w in S(old("Latin"),300).names} if l=="Latin" else goldof(l,"Latin"); s=gospel(l,38000); t_,x=emb(s,130,25); g_,y=emb(old("Latin"),220,25); used=set(); pr=[]
        for i,w in enumerate(t_.names):
            c=[j for j,q in enumerate(g_.names) if (w,q) in go and j not in used]
            if c: pr.append((i,c[0])); used.add(c[0])
        i,j=map(list,zip(*pr)); o=np.triu_indices(len(pr),1); a,b=D_(x)[np.ix_(i,i)],D_(y)[np.ix_(j,j)]; q=np.random.default_rng(0); z=[np.corrcoef(a[o],b[np.ix_(p,p)][o])[0,1] for p in(q.permutation(len(j)) for _ in range(200))]; print(f"{l} gospels v Latin Old Testament: {len(pr)} pairs, r {np.corrcoef(a[o],b[o])[0,1]:.2f} (luck at most {np.quantile(z,.99):.2f})",flush=True)
