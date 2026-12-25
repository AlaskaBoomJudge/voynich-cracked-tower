"""User's question (2026-12-24): is Voynich word order more random than people inventing text? Quick look, no rules fixed beforehand.
Every text is cut into pieces as long as the 38 volunteers' pages. All figures = seen / expected when words are reshuffled inside the piece, pooled; 90% range by resampling pieces."""
import zipfile,re,collections,random,os,io
import numpy as np
H=os.path.dirname(os.path.abspath(__file__)); R=os.path.join(H,"..")
rd=lambda f:[x for l in open(os.path.join(R,"recut",f+".txt"),encoding="utf-8") if (x:=l.split())]
z=zipfile.ZipFile(R+"/data/raw/gibberish2022/gibberish_transcriptions.zip"); G=[]
for n in sorted(z.namelist()):
    if n.endswith(".txt") and "__MACOSX" not in n:
        t=z.read(n).decode("utf-8","replace").lower(); L=[w for l in t.split("\n") if (w:=re.findall(r"[^\W\d_]+",l))]
        if sum(map(len,L))>=60: G.append([w for l in L for w in l])
size=[len(g) for g in G]
def cut(L,k,seed):
    w=[x for l in L for x in l]; r=random.Random(seed); o=[]
    for _ in range(k):
        for n in size: i=r.randrange(0,len(w)-n); o.append(w[i:i+n])
    return o
def st(w):
    n=len(w); c=collections.Counter(zip(w,w[1:])); a=np.array([sum(w[i]==w[i+k] for i in range(n-k)) for k in(1,2,3,4,5)],float); far=np.mean([sum(w[i]==w[i+k] for i in range(n-k)) for k in range(15,31)])
    j=collections.Counter((x[-1],y[0]) for x,y in zip(w,w[1:])); m=sum(v*v for v in j.values())
    return np.r_[sum(v*(v-1)//2 for (x,y),v in c.items() if x!=y),a[0],a[1],a[2:5].mean(),far,m]
def go(U,seed=1,K=60):
    r=random.Random(seed); T=[];E=[]
    for w in U:
        T.append(st(w)); s=[]
        for _ in range(K): q=w[:]; r.shuffle(q); s.append(st(q))
        E.append(np.mean(s,0))
    T=np.array(T);E=np.array(E); q=np.random.default_rng(1); B=[]
    for _ in range(400): i=q.integers(0,len(T),len(T)); B.append(T[i].sum(0)/np.maximum(E[i].sum(0),1e-9))
    return T.sum(0)/E.sum(0),np.percentile(B,5,0),np.percentile(B,95,0),T.sum(0)
X={"PEOPLE INVENTING (38)":G}
for n,f in(("Voynich ZL scribes 2+3","texts/voynich_ZL_23"),("Voynich IT scribes 2+3","texts/voynich_IT_23"),("Voynich ZL scribe 1","texts/voynich_ZL_1"),("join-only look-alike","texts/seam_ZL_23_1"),("self-copying program","texts/selfcopy_1"),("self-copying program 2","texts/selfcopy_2"),("Latin herbal","texts/latin_clean"),("Italian","texts/italian_clean"),("German","texts/german_clean"),("Paris French","texts3/Paris_fr.")): X[n]=cut(rd(f),4,7)
print("pages",len(G),"words",sum(size)); print(f"{'seen / luck':26s}"+"".join(f"{h:>24s}" for h in("same pair comes back","word doubled","same word 2 apart","3-5 apart","15-30 apart","end-start fit")))
for n,U in X.items(): r,a,b,t=go(U); print(f"{n:26s}"+"".join(f"{f'{x:.2f} [{l:.2f}-{h:.2f}]':>24s}" for x,l,h in zip(r,a,b))+f"   (pairs seen {t[0]:.0f})")
