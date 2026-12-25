"""Pilot: line up two word maps by shared words, then find hidden shared words. Written before scoring; practice printed first."""
import sys,re,unicodedata; sys.path.insert(0,"pixels")
from dig import *
from collections import Counter
rng=np.random.default_rng(5); NA,NB=10400,21000; B="data/raw/medieval_books/"
def norm(t): return re.findall(r"[^\W\d_]+","".join(c for c in unicodedata.normalize("NFD",t.lower()) if not unicodedata.combining(c)))
def book(p,n,s=.1): w=norm(open(B+p,encoding="utf8",errors="ignore").read()); i=int(s*max(0,len(w)-n)); w=w[i:i+n]; return [w[j:j+170] for j in range(0,len(w),170)]
def voy(ks): return [[w for l in L for w in l[0]] for n,L in PG if ((meta.get(n) or {}).get("H") or "x") in ks]
def trim(P,n):
    o=[];k=0
    for p in P:
        if k>=n: break
        o.append(p[:n-k]); k+=len(o[-1])
    return o
def counts(P,V,ctx,win=2):
    iv={w:i for i,w in enumerate(V)}; ic={w:i for i,w in enumerate(ctx)}; L=np.zeros((len(V),len(ctx))); R=L.copy()
    for p in P:
        for i,w in enumerate(p):
            if w in iv:
                for d in range(1,win+1):
                    if i-d>=0 and p[i-d] in ic: L[iv[w],ic[p[i-d]]]+=1/d
                    if i+d<len(p) and p[i+d] in ic: R[iv[w],ic[p[i+d]]]+=1/d
    M=np.c_[L,R]; e=M.sum(1,keepdims=True)*M.sum(0,keepdims=True)/M.sum(); Z=(M-e)/np.sqrt(e+.5); return Z/np.maximum(np.linalg.norm(Z,axis=1,keepdims=True),1e-9)
def test(PA,PB,k=80,hide=.25,reps=40):
    fa,fb=[Counter(w for p in P for w in p) for P in(PA,PB)]; na,nb=sum(fa.values()),sum(fb.values())
    sh=sorted([w for w in fa if fa[w]>=8 and fb[w]>=8],key=lambda w:-min(fa[w]/na,fb[w]/nb))[:k]; n=len(sh)
    r={"map":[], "frequency":[], "map top5":[]}; 
    for _ in range(reps):
        q=rng.permutation(n); h=[sh[i] for i in q[:int(hide*n)]]; a=[sh[i] for i in q[int(hide*n):]]
        X=counts(PA,h,a); Y=counts(PB,h,a); S=X@Y.T; m=len(h); rk=(S>np.diag(S)[:,None]).sum(1)
        F=-abs(np.log([[fa[u]/na*nb/fb[v] for v in h] for u in h])); rf=(F>np.diag(F)[:,None]).sum(1)
        r["map"].append((rk==0).mean()); r["map top5"].append((rk<5).mean()); r["frequency"].append((rf==0).mean())
    return n,m,{k:round(100*np.mean(v)) for k,v in r.items()}
def shuf(P): return [list(rng.permutation(p)) for p in P]
def deal(P):
    w=[x for p in P for x in p]; w=list(rng.permutation(w)); o=[];i=0
    for p in P: o.append(w[i:i+len(p)]); i+=len(p)
    return o
J=[("Latin herbal / Latin medicine","latin_herbarium_egerton747.txt","latin_platearius_practica.txt"),("Latin stars / Latin medicine","latin_michael_scot_liber_introductorius.txt","latin_platearius_practica.txt"),("Latin herbal / Latin stars","latin_herbarium_egerton747.txt","latin_michael_scot_liber_introductorius.txt"),("Castilian stones / medicine","castilian_lapidario_alfonso_x.txt","castilian_sevillana_medicina.txt"),("Castilian stars / medicine","castilian_libros_saber_astronomia.txt","castilian_lilio_medicina_gordonio.txt")]
def show(n,a,b): print(f"{n:44s}",*test(a,b),flush=True)
print("shared words, hidden each time, % of hidden words found first try")
for n,a,b in J: show(n,book(a,NA),book(b,NB))
a,b=book(J[0][1],NA),book(J[0][2],NB); show("Latin, words shuffled inside pages",shuf(a),shuf(b))
v1,v2,v3,v23=voy("1"),voy("2"),voy("3"),voy("23")
if len(sys.argv)>1:
    show("Voynich A (scribe 1) / B (scribes 2+3)",v1,trim(v23[::2]+v23[1::2],NB)); show("  same, shuffled inside pages",shuf(v1),shuf(v23)); show("  same, dealt over whole book",deal(v1),deal(v23))
    show("Voynich B scribe 2 / B scribe 3",v2,v3); show("  same, shuffled inside pages",shuf(v2),shuf(v3)); show("Voynich A even / odd pages",v1[::2],v1[1::2]); show("  same, shuffled inside pages",shuf(v1[::2]),shuf(v1[1::2]))
