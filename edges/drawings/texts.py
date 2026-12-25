"""Real texts poured straight on into scribe 1's lines (raw tie, place matched): is their own tie visible at 517 drawings?"""
from base2 import *
D=ROOT+"/"; R=[x for x in read("ZL") if x["h"]=="1"]; N=sum(len(x["w"]) for x in R)
lat=lambda f:re.findall(r"[^\W\d_]+",open(D+f,encoding="utf8").read().lower()); sp=lambda f:open(D+f,encoding="utf8").read().split()
def homo(w,k,seed): r=np.random.default_rng(seed); return ["".join(chr(0x4e00+(ord(c)%2000)*8+int(r.integers(k))) for c in x) for x in w]
M="data/raw/medieval_books/";V="data/raw/latin_verse/"; mac=lat(M+"latin_macer_floridus.txt"); pla=lat(M+"latin_platearius_practica.txt"); cc=lat(M+"castilian_macer_herbolario_ms.txt")
T={"verse Macer":mac,"verse Vergil":lat(V+"vergil_georgics.txt"),"verse Ovid":lat(V+"ovid_metamorphoses1_2.txt"),"prose Platearius":pla,"prose Castilian herbal":cc,"prose Italian (Aldobrandino)":lat(M+"italianmed_aldobrandino_libro_cura_malattie.txt"),
 "Macer, each sign 2 disguises":homo(mac,2,1),"Castilian, each sign 2 disguises":homo(cc,2,1),"Naibbe cipher":sp("recut/texts/naibbe.txt"),"self-copying 1":sp("recut/texts/selfcopy_1.txt"),"self-copying 2":sp("recut/texts/selfcopy_2.txt"),
 "join-only look-alike":sp("recut/texts/seam_ZL_1_1.txt")}
print("text | ordinary tie bits | carry share median (5% to 95%), poured straight on | same, words after drawings swapped among drawings of a page | can the two be told apart (90% bands clear of 0.5)?")
for n,w in T.items():
    A=[];B=[];o=[]
    for k in range(60):
        r=np.random.default_rng(k); s=int(r.integers(len(w))); q=(w[s:]+w[:s])*(1+N//len(w)); i=0; X=[]
        for x in R: X.append(dict(x,w=[units(y) if n[:4] in("self","Naib") else y for y in q[i:i+len(x["w"])]])); i+=len(x["w"])
        P=pairs(X); z=Score(P,{"raw":RAW},match=False).calc("raw"); A.append(z[3]); o.append(z[1])
        g=defaultdict(list)
        for j,p in enumerate(P):
            if p[3]=="g": g[p[0]].append(j)
        Q=list(P)
        for v in g.values():
            for a,b in zip(v,r.permutation(v)): Q[a]=P[a][:9]+(P[b][9],)+P[a][10:]
        B.append(Score(Q,{"raw":RAW},match=False).calc("raw")[3])
    a=np.percentile(A,[50,5,95]);b=np.percentile(B,[50,5,95]); print(f"{n:32s} | {np.mean(o):.3f} | {a[0]:.2f} ({a[1]:.2f} to {a[2]:.2f}) | {b[0]:.2f} ({b[1]:.2f} to {b[2]:.2f}) | {'yes' if a[1]>.5>b[2] else 'no'}",flush=True)
