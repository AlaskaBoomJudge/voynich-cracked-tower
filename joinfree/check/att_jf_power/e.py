"""over-control: (1) dress where words of like company get like endings / like beginnings (grammar in the ends); join held or not; same with ends dealt at random (as many comparisons, no grammar in them).
(2) plain books: hold nothing / 1-1 / 2-2 / 2-2 with the ends dealt out at random among words of like frequency (same loss of comparisons, no grammar lost).
(3) combined realistic dress"""
from core import *
from ab import hash_,make,O,HB,filler,cutjoin,shuf
from multiprocessing import Pool
from scipy.cluster.vq import kmeans2
FI=collections.Counter(w[:2] for w in fl(V) if len(w)>2); LA=collections.Counter(w[-2:] for w in fl(V) if len(w)>2)
def classes(b,nc,seed):
    """classes of words by what follows (->ending) and by what comes before (->beginning), from the book's own neighbour counts"""
    c=collections.Counter(b); ty=[w for w,_ in c.most_common()]; top={w:i for i,w in enumerate(ty[:300])}; ix={w:i for i,w in enumerate(ty)}
    Rn=np.zeros((len(ty),301)); Ln=np.zeros((len(ty),301))
    for x,y in zip(b,b[1:]): Rn[ix[x],top.get(y,300)]+=1; Ln[ix[y],top.get(x,300)]+=1
    out=[]
    for A in(Rn,Ln):
        n=A.sum(1,keepdims=True); p=A.sum(0)/A.sum(); Z=(A/np.maximum(n,1)-p)/np.sqrt(p+1e-4)*np.sqrt(n/(n+20)); k=300; U,s,Vt=np.linalg.svd(Z[:k],full_matrices=False); E=Z@Vt[:10].T; np.random.seed(seed); C,_=kmeans2(E[:k],nc,minit="++",seed=seed); lab=((E[:,None]-C[None])**2).sum(2).argmin(1); out.append(dict(zip(ty,lab)))
    return ty,out[0],out[1]
def grammar(n,seed,nc=14,rnd=False):
    b=book(n); ty,after,before=classes(b,nc,seed); r=random.Random(seed)
    if rnd: # same class sizes, dealt at random among words of like frequency
        for d in(after,before):
            for j in range(0,len(ty),12): x=ty[j:j+12]; v=[d[w] for w in x]; r.shuffle(v); d.update(zip(x,v))
    c=collections.Counter(b); rank=lambda d:[k for k,_ in sum((collections.Counter({d[w]:c[w]}) for w in ty),collections.Counter()).most_common()]
    en=dict(zip(rank(after),[k for k,_ in LA.most_common(nc)])); be=dict(zip(rank(before),[k for k,_ in FI.most_common(nc)])); mid=[w[2:-2] for w in fl(V) if len(w)>3]; have=set(); m={}
    for w in ty:
        tr=0
        while True:
            tr+=1; z=be[before[w]]+(r.choice(mid) if len(have)<150 or r.random()<.5 else r.choice(mid)+r.choice("eio"))+"".join(r.choice(IN) for _ in range(tr//20))+en[after[w]]
            if z not in have: break
        have.add(z); m[w]=[z]
    return write(b,lambda w,r:m[w],seed)
def tie(L):
    """join strength: what the last two signs tell about the next first two, bits, over reshuffled pairs"""
    P=[(a[-2:],b[:2]) for x in L for a,b in zip(x,x[1:])]; h=lambda P:sum(v/len(P)*math.log2(v*len(P)/(A[k[0]]*B_[k[1]])) for k,v in collections.Counter(P).items())
    A=collections.Counter(a for a,_ in P); B_=collections.Counter(b for _,b in P); r=random.Random(1); y=[b for _,b in P]; t=h(P); r.shuffle(y); return t-h(list(zip([a for a,_ in P],y)))
def job(a):
    k,n=a; o={}
    if k.startswith("grammar"):
        L=grammar(n,3+hash_(n),14,"random" in k); o["tie"]=tie(L); o["held none"]=run(L,e=(0,0))["z"]; o["held 2-2"]=(r:=run(L))["z"]; o["var"]=r["var"]; o["no twins"]=run(L,nonear=True)["z"]
    if k=="plain":
        L=like(book(n),V); c=collections.Counter(fl(L)); ty=[w for w,_ in c.most_common()]
        for q,e in(("held none",(0,0)),("held 1-1",(1,1)),("held 2-2",(2,2))): r=run(L,e=e); o[q]=r["z"]; o[q+" var"]=r["var"]
        for q,e in(("1-1",1),("2-2",2)):
            z=[]
            for s in(1,2,3):
                r=random.Random(s); ka={};kb={}
                for d,f in((ka,lambda w:w[-e:]),(kb,lambda w:w[:e])):
                    for j in range(0,len(ty),12): x=ty[j:j+12]; v=[f(w) for w in x]; r.shuffle(v); d.update(zip(x,v))
                y=run(L,ka=ka,kb=kb); z.append(np.r_[y["z"],y["var"]])
            o["dealt "+q]=np.mean(z,0)
    if k=="combined":
        b=book(n); s=hash_(n); L=cutjoin(filler(b,.2,s,HB),.05,s); r=run(L); o["held 2-2"]=r["z"]
    if k=="combined shuffled":
        b=shuf(book(n),1); s=hash_(n); L=cutjoin(filler(b,.2,s,HB),.05,s); r=run(L); o["held 2-2"]=r["z"]
    if k=="VOY": L=V if n=="ZL" else IT; o["tie"]=tie(L); o["held none"]=run(L,e=(0,0))["z"]
    return a,o
if __name__=="__main__":
    MORE=["F116_astrological_medicine_German","F112_lives_of_the_Fathers_German","latin_platearius_pract","F218_Lancelot_in_prose_German"]
    J=[("VOY","ZL"),("VOY","IT")]+[(k,n) for k in("grammar in ends","grammar random ends","plain","combined") for n in list(FR)+MORE]+[("combined shuffled",n) for n in FR]
    with Pool(5) as p:
        for a,o in p.imap(job,J): print(f"{a[0]:20s} {a[1][:14]:14s} "+" | ".join(f"{k} "+(f"{v:.3f}" if np.ndim(v)==0 else f"rep {v[0]:.1f} grp {v[3]:.1f}"+(f" var {100*v[4]:.1f}" if len(v)>4 else "")) for k,v in o.items()),flush=True)
