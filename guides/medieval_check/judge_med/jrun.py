from jbase import *
import time
N=21700
def variants(s,probs,seed):
    r=random.Random(seed); ks=range(len(probs)); return [(a,[f"{w}~{r.choices(ks,probs)[0]}" for w in x]) for a,x in s]
def splitjoin(s,p,seed):
    r=random.Random(seed); o=[]
    for a,x in s:
        y=[]; i=0
        while i<len(x):
            w=x[i]
            if i+1<len(x) and r.random()<p: y.append(w+x[i+1]); i+=2; continue
            if len(w)>1 and r.random()<p: c=r.randrange(1,len(w)); y+=[w[:c],w[c:]]
            else: y.append(w)
            i+=1
        o.append((a,y))
    return o
def glue(s,L):
    """write each small word joined to the next word (one small word at a time, so 'e de la x' -> 'ede lax')"""
    L=set(L.split()); o=[]
    for a,x in s:
        y=[]; i=0
        while i<len(x):
            if x[i] in L and i+1<len(x): y.append(x[i]+x[i+1]); i+=2
            else: y.append(x[i]); i+=1
        o.append((a,y))
    return o
def shuffled(s,seed=4):
    r=random.Random(seed); o=[]
    for a,x in [y for h in halves(s,500) for y in h]: x=list(x); r.shuffle(x); o.append((a,x))
    return sorted(o,key=lambda z:z[0])
from bigguide import sample
def jobs():
    B={l:lang(l) for l in HID}; C={}
    def G(l,h=""):
        if (l,h) not in C: C[l,h]=S([x for a,v in B[l].items() if a!=h for x in v],220)
        return C[l,h]
    J=[]
    def add(n,s,l,h="",seed=0,isl=8): J.append((n,s,G(l,h),seed,isl))
    La,Ca,It="latin","castilian","italianmed"; eg,sc,pla,to,ba=HID[La]; chi=HID[Ca][0]; cre,col=HID[It]
    bk=lambda l,h,n=N:cut(B[l][h],n)
    P2=(1,1); P7=(.7,.15,.15); LG="et in de ad ex cum per a ab non ut"; IG="e et di la lo de a in le il con per da i"; CG="e y et de la el los las lo en a"
    add("Voynich ZL 1 LM (repeat of published 4%)",vtext("ZL","1"),La)
    add("Egerton 2 spellings, damage A",variants(bk(La,eg),P2,101),La,eg)
    add("Egerton 2 spellings, damage B",variants(bk(La,eg),P2,102),La,eg,3)
    add("Platearius 2 spellings",variants(bk(La,pla),P2,101),La,pla)
    add("Platearius 70/15/15",variants(bk(La,pla),P7,101),La,pla)
    add("Platearius 70/15/15 + splitjoin .1",cut(splitjoin(variants(bk(La,pla),P7,101),.1,5),N),La,pla)
    add("Platearius small words joined",cut(glue(B[La][pla],LG),N),La,pla)
    add("Bacon 70/15/15",variants(bk(La,ba),P7,101),La,ba)
    add("Crescenzi 2 spellings",variants(bk(It,cre),P2,101),It,cre)
    add("Crescenzi 70/15/15",variants(bk(It,cre),P7,101),It,cre)
    add("Crescenzi 70/15/15 + splitjoin .1",cut(splitjoin(variants(bk(It,cre),P7,101),.1,5),N),It,cre)
    add("Crescenzi small words joined",cut(glue(B[It][cre],IG),N),It,cre)
    add("Libro dei colori 2 spellings",variants(bk(It,col),P2,101),It,col)
    add("Libro dei colori 70/15/15",variants(bk(It,col),P7,101),It,col)
    add("Chirino 2 spellings, other damage",variants(bk(Ca,chi),P2,101),Ca,chi)
    add("Chirino small words joined",cut(glue(B[Ca][chi],CG),N),Ca,chi)
    add("Spanish gospels small words joined CA",cut(glue(gospel("Spanish",32000),CG),N),Ca)
    add("Voynich ZL 1 CA seed 3",vtext("ZL","1"),Ca,"",3)
    add("Voynich ZL 1 IT seed 3",vtext("ZL","1"),It,"",3)
    add("Voynich ZL 23 LM seed 3",vtext("ZL","23"),La,"",3)
    add("Voynich IT 1 LM seed 3",vtext("IT","1"),La,"",3)
    add("English shuffled LM",shuffled(gospel("English",N)),La)
    add("German shuffled LM",shuffled(gospel("German",N)),La)
    add("Hungarian shuffled LM",shuffled(gospel("Hungarian",N)),La)
    A={"Pliny":pl(),"Celsus":P("celsus*.tess")+ISI(),"Columella":P("columella*.tess"),"Livy":P("exam/livy*.tess"),"Jerome":P("exam/jerome*.tess")}; OLD=old("Latin"); BG=[]
    for h in("Jerome","Columella","Livy"):
        mix=[x for a,v in A.items() if a!=h for x in v]; BG.append((f"{h} mixed 300k draw 2",cut(A[h],N),S(sample(mix,300000,2),220),2))
    BG.append(("Jerome Bible 300k draw 3",cut(A["Jerome"],N),S(sample(OLD,300000,3),220),3)); BG.append(("Jerome mixed 300k draw 3",cut(A["Jerome"],N),S(sample([x for a,v in A.items() if a!="Jerome" for x in v],300000,3),220),3))
    J.append(("Voynich ZL 23 CA, search 3x longer",vtext("ZL","23"),G(Ca),4,24)); J.append(("Picatrix CA, search 3x longer",bk(Ca,HID[Ca][4]),G(Ca,HID[Ca][4]),4,24))
    return J,BG
base_=lambda w:w.split("~")[0]
if __name__=="__main__":
    J,BG=jobs(); print(len(J),"rows +",len(BG),flush=True); t0=time.time()
    def big():
        for n,s,G,sd in BG:
            h,K=disguise(s,7); T=S(h,130); R=full(T,G,p,seed=sd,islands=8,n0=40); gs=set(G.names); q=[K[w]==G.names[j] for w,j in list(zip(T.names,R[0][1]))[:100] if K[w] in gs]; print(f"[{(time.time()-t0)/60:.0f}m] BIG {n}: right {sum(q)} of {len(q)} = {100*np.mean(q):.0f}%",flush=True)
    with Pool(4) as p:
        for k0,(n,s,G,sd,isl) in enumerate(J):
            if k0==24: big()
            h,K=disguise(s,7); o=[]
            for k,H in enumerate(halves(h,500)): T=S(H,130); R=full(T,G,p,seed=sd*10+k+1,islands=isl,n0=40); o.append({w:G.names[j] for w,j in zip(T.names,R[0][1])})
            a,b=o; W=[w for w in list(a)[:110] if w in b]; m=len(W); r=np.random.default_rng(0); f=lambda q:np.mean([a[W[x]]==b[W[q[x]]] for x in range(m)]); z=[f(np.concatenate([r.permutation(np.arange(i,min(i+12,m))) for i in range(0,m,12)])) for _ in range(1000)]; ag=[w for w in W if a[w]==b[w]]
            print(f"[{(time.time()-t0)/60:.0f}m] {n:42s} {len(ag)} of {m} = {100*len(ag)/m:.0f}% (luck {100*np.mean(z):.0f}, 99th {100*np.quantile(z,.99):.0f}) right {sum(base_(K[w])==a[w] for w in ag)} | {[(K[w],a[w]) for w in ag][:12]}",flush=True)
