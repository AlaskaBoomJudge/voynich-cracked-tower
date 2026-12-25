import sys;sys.path.insert(0,"subject/skeleton")
from core import *
V=pickle.load(open("subject/skeleton/voy.pkl","rb"));r=np.random.default_rng(9);FA={}
for s,P in V.items():
    G=[seam(P,r,.4) for _ in range(100)];FA[s]=(behave(P,50,r,perm=False),[(g,behave(g,50,r,perm=False)) for g in G])
hit=0;keep={}
for x,z in [(a,b) for p in PAIRS for a,b in(p,p[::-1])]:
    d,G=FA[x];p=pair(V[x],V[z],r,d);q=[pair(g,V[z],r,dg)["aucf"] for g,dg in G];t=np.nanpercentile(q,95);hit+=p["aucf"]>t
    keep.setdefault(x,{})[z]={w for w,y in zip(d["top"],p["y"]) if y}
    print(f"{x}>{z} shared {p['shared']:.2f} steady {p['steady']:.2f} coverB {p['coverB']:.2f} keep {p['keep']:.2f} auc {p['auc']:.2f} aucf {p['aucf']:.2f} fakes median {np.nanmedian(q):.2f} 95th {t:.2f}",flush=True)
print("pairs above the 95th",hit,"of 12")
C={s:Counter(flat(P)) for s,P in V.items()};T={s:{w for w,_ in c.most_common(50)} for s,c in C.items()};al=set.intersection(*T.values());print("in all four top 50s:",{w:[round(1000*C[s][w]/sum(C[s].values()),1) for s in V] for w in al})
B=set.intersection(*[T[s] for s in V if s[0]!="1"]);print("in all three style B top 50s:",len(B),{w:[round(1000*C[s][w]/sum(C[s].values()),1) for s in V] for w in B})
# books: how many words are in all four top 50s for four books of one language on four subjects
SHs=SH;n=[]
D={k:(tok(v[0]),v[2]) for k,v in T12.items() if v[1]=="LA"}
from itertools import product
for h,b,s,m in product(*[[k for k,v in D.items() if v[1]==q] for q in "HBSR"]):
    t=[{w for w,_ in Counter(flat(cut(D[k][0],SH[c],r))).most_common(50)} for k,c in zip((h,m,b,s),("1A plants","2B plants","2B baths","3B stars"))];a=set.intersection(*t);n.append(len(a));print(h,b,s,m,len(a)," ".join(a))
print("Latin median",np.median(n))
