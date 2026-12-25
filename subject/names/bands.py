"""which words avoid page borders: true over random straddles, by how common the word is (share of the section)"""
from core import *
def band(U,lo,hi,D,rng,R=1000):
    N=Counter(w for u in U for w in u); T=sum(map(len,U)); q=[w for u in U for w in u]; b=np.cumsum([len(u) for u in U])[:-1]; n=len(q); b=b[(b>=D)&(b<=n-D)]; c=np.zeros(n+1); at=defaultdict(list)
    for i,w in enumerate(q):
        if N[w]>1 and lo*T<N[w]<=hi*T: at[w].append(i)
    for p in at.values():
        for i,x in enumerate(p):
            for y in p[i+1:]:
                if y-x>D: break
                c[x+1:y+1]+=1
    r=np.array([c[rng.integers(D,n-D,len(b))].sum() for _ in range(R)]); return f"{c[b].sum()/max(1e-9,r.mean()):.2f}({(1+(r<=c[b].sum()).sum())/(R+1):.3f})"
if __name__=="__main__":
    r=np.random.default_rng(3); BB=((0,.0015),(.0015,.005),(.005,.02),(.02,1)); print("bands: under .15%, .15 to .5%, .5 to 2%, over 2%")
    for si,sec in enumerate(SEC):
        V,_=voynich(*SEC[sec]); lens=[len(u) for u in V]; D={"page":40,"par":20}[SEC[sec][3]]; print("==",sec); T={"VOYNICH":V}
        for n in["egerton","macerlat","macercas","crescenzi","pozzuoli","stars"]: T[n]=shape(book(n),lens,np.random.default_rng([si,1]))[0]
        for i in(.1,.2,.4): T[f"Voynich words, page copier {i}"]=copier(V,r,i)
        T["Voynich words, near copier .4"]=copier(V,r,.4,40)
        for n,U in T.items():
            if len(U)>7: print(f"  {n:32s}"," ".join(band(U,a,b,D,r) for a,b in BB),flush=True)
