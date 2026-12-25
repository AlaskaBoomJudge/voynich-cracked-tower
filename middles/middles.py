import sys,re,json; sys.path.insert(0,"pixels")
from dig import *
rng=np.random.default_rng(5)
def lines(h,s):
    O=[]
    for n,L in PG:
        m=meta.get(n,{})
        if m.get("H")==h and m.get("L")==s:
            for l in L:
                if not l[1] and len(l[0])>4: O.append((n,l[0][1:-1]))
    return O
def book(f,shape):
    w=re.findall(r"[^\W\d_]+",open("data/raw/medieval_books/"+f,encoding="utf8",errors="ignore").read().lower()); need=sum(len(l) for _,l in shape); 
    if len(w)<need: return None
    i=(len(w)-need)//2; O=[]
    for n,l in shape: O.append((n,w[i:i+len(l)])); i+=len(l)
    return O
def cut2(w): # same blunt cut for every language: first sign, last two signs
    return (w[:1],w[1:-2],w[-2:]) if len(w)>3 else (w[:1],"",w[1:])
def mi(a,b):
    A=np.unique(a,return_inverse=True)[1]; B=np.unique(b,return_inverse=True)[1]; n=len(a); c=Counter(zip(A.tolist(),B.tolist())); x=np.bincount(A); y=np.bincount(B); return sum(v/n*np.log2(v*n/(x[i]*y[j])) for (i,j),v in c.items())
def H(a): p=np.array(list(Counter(a).values()),float); p/=p.sum(); return -(p*np.log2(p)).sum()
def cap(x,k=40):
    top={w for w,_ in Counter(x).most_common(k)}; return np.array([w if w in top else "*" for w in x])
def study(O,cut,K=60):
    P=[[cut(w) for w in l] for _,l in O]; pg=np.array([n for (n,l) in O for _ in l]); nm="start middle end whole".split(); F=[np.array(cap([p[j] for l in P for p in l])) for j in range(3)]+[cap([w for _,l in O for w in l])]; raw=[[p[j] for l in P for p in l] for j in range(3)]
    e=np.cumsum([0]+[len(l) for l in P]); a=np.concatenate([np.arange(s,t-1) for s,t in zip(e,e[1:]) if t-s>1]); b=a+1; r={}
    groups=[np.where(pg==p)[0] for p in np.unique(pg)]
    def shuf(cond=None):
        q=np.arange(len(pg))
        for g in groups:
            if cond is None: q[g]=rng.permutation(g)
            else:
                for c in np.unique(cond[g]): s=g[cond[g]==c]; q[s]=rng.permutation(s)
        return q
    S=[shuf() for _ in range(K)]
    for x,y,t in ((2,0,"end > next start"),(1,1,"middle > next middle"),(2,1,"end > next middle"),(1,0,"middle > next start"),(3,3,"word > next word")):
        o=mi(F[x][a],F[y][b]); z=np.array([mi(F[x][a],F[y][q][b]) for q in S]); r[t]=(o-z.mean(),(o-z.mean())/z.std())
    ed=np.array([p+"|"+q for p,q in zip(raw[0],raw[2])]); S2=[shuf(ed) for _ in range(K)]; o=mi(F[1][a],F[1][b]); z=np.array([mi(F[1][q][a],F[1][q][b]) for q in S2]); r["middle > next middle, edges held"]=(o-z.mean(),(o-z.mean())/z.std())
    # page flavour: chance that two words of a page share it, over two words of different pages
    for j in range(3):
        n=len(pg); c=Counter(raw[j]); al=sum(v*(v-1) for v in c.values()); sm=sum(v*(v-1) for g in groups for v in Counter(raw[j][i] for i in g).values()); np_=sum(len(g)*(len(g)-1) for g in groups); r["page clump "+nm[j]]=((sm/np_)/((al-sm)/(n*(n-1)-np_)),0)
    r["bits"]=[H(x) for x in raw]+[H([w for _,l in O for w in l])]; r["kinds"]=[len(set(x)) for x in raw]; r["empty"]=np.mean([x=="" for x in raw[1]]); r["top"]=Counter(raw[1]).most_common(12); return r
def show(t,r): print(f"\n{t}\n  bits start/middle/end/whole "+" ".join(f"{x:.2f}" for x in r["bits"]),"| kinds",r["kinds"],f"| no middle {r['empty']:.2f}\n  tie in bits (z): "+"; ".join(f"{k} {v[0]:.3f} ({v[1]:.1f})" for k,v in r.items() if ">" in k)+"\n  page clumping: "+", ".join(f"{k[11:]} {v[0]:.2f}" for k,v in r.items() if k.startswith("page"))+"\n  commonest middles",r["top"],flush=True)
for h,s,t in(("1","A","scribe 1"),("2","B","scribe 2"),("3","B","scribe 3")):
    O=lines(h,s); print("\n########",t,sum(len(l) for _,l in O),"words"); show(t+", blunt cut",study(O,cut2)); show(t+", my own word parts",study(O,lambda w:tuple(parts(w))))
    if h!="1":
        for f in("latin_viterbo_de_balneis.txt","latin_herbarium_egerton747.txt","latin_michael_scot_liber_introductorius.txt","italianmed_crescenzi_libro_sesto_orti_erbe_volgarizzamento.txt","castilian_macer_herbolario_ms.txt"):
            Q=book(f,O)
            if Q: show(f[:-4]+", blunt cut",study(Q,cut2))
