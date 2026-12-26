"""(b) line maker, versions 1 to 4, refitted and published settings, small and big learning set, 10 texts each. line_var.py fit | run"""
from fair import *; import line_own as LW, time, loader as LO
SRCF={1:"line_fit_B",2:"line2_fit_B",3:"line3_fit_B",4:"line4_fit_B"}; FS=json.load(open(R3/"fits.json"))
def big(m):
    """every paragraph page of the same style outside the judged sheets (their other pages left out too), in the author's own loader"""
    P=LW.allpages(); D={p.name:p for p in P}; lay=RV.read(B/f"give/{m}.layout.txt"); no={(D[y.name].quire,D[y.name].bifolio) for y in lay}; nl={D[y.name].leaf for y in lay}
    return [p for p in P if p.language==m[0] and (p.quire,p.bifolio) not in no and p.leaf not in nl and any(l.kind[0]=="P" and l.words for l in p.lines)]
def pages(m,size): return big(m) if size=="big" else RV.read(B/f"give/{m}.learn.txt")
def careful(a):
    """the author's search (same draws), then the 20 best settings are tried again with 10 fresh seeds and the best mean wins"""
    m,size,v=a; t0=time.time(); mod,dr,nr,D,N=RV.MAK[v]; pg=pages(m,size); L=mod.learn(pg); q=lambda t:RV.V["quick_text"](RV.ME.from_words(t,LO.glyphs)); tg=q([[l.words for l in p.lines if l.kind[0]=="P" and l.words] for p in pg]); rng=random.Random(20261229); T_=[]; f=lambda s,sd:RV.V["loss"](q(mod.make(s,L,L["shape"],seed=sd)),tg,"wide")
    for i in range(D): s=RV.R[dr](rng); T_.append((f(s,1000+i),i,s))
    for i in range(N): b=sorted(T_,key=lambda x:x[0])[:10]; s=RV.R[nr](b[i%10][2],rng); T_.append((f(s,1000+D+i),D+i,s))
    T_.sort(key=lambda x:x[0]); c=sorted([(np.mean([f(s,9000+k) for k in range(10)]),j,l,s) for j,(l,_,s) in enumerate(T_[:20])],key=lambda x:x[0]); return f"{m}.{size}.{v}",dict(author=T_[0][2],author_loss=T_[0][0],author_true=[x for x in c if x[1]==0][0][0],careful=c[0][3],careful_true=c[0][0],words=sum(L["stock"][1]),pages=len(pg),seconds=round(time.time()-t0))
def setting(v,how,m,G):
    if how=="published": return json.load(open(RV.LM/f"results/{SRCF[v]}.json"))["best"]["setting"]
    if how=="refit": return FS[f"{m}.{v}"]["setting"]
    k,size=how.split(","); return G[f"{m}.{size}.{v}"][k]
def job(a):
    v,how,size,m=a; mod=RV.MAK[v][0]; G=json.load(open(A/"line_fits.json")) if "," in how else {}; L=mod.learn(pages(m,size)); lay=RV.read(B/f"give/{m}.layout.txt"); sh=[[(l.starts_paragraph,len(l.words)) for l in p.lines] for p in lay]; s=setting(v,how,m,G); X=[mod.make(s,L,sh,seed=5000+n) for n in range(10)]
    X=[[[[LW_fix(w) for w in l] for l in p] for p in t] for t in X]; X=to_text(X,lay); return a,([s34(t,m,n) for n,t in enumerate(X)],det1(X,m)),sum(L["stock"][1])
def LW_fix(w): return re.sub(r"[\uE000-\uF8FF]",lambda k:k.group() if k.group() in RV.DEC else "@%d;"%(ord(k.group())-0xE000),w)
if __name__=="__main__":
    if sys.argv[1]=="fit":
        with PPE4() as p: G=dict(p.map(careful,[(m,s,2) for s in("big","small") for m in ("B2","B1","A1","A2")]))
        json.dump(G,open(A/"line_fits.json","w"),indent=1)
        for k,g in G.items(): print(k,"words",g["words"],"pages",g["pages"],"| loss as the author reads it %.2f, on 10 new seeds %.2f | careful pick %.2f"%(g["author_loss"],g["author_true"],g["careful_true"]),g["careful"],g["seconds"],"s")
    else:
        VS=[(v,h,"small") for v in (1,2,3,4) for h in("refit","published")]+[(v,"published","big") for v in(1,2,3,4)]+[(2,"careful,small","small"),(2,"careful,big","big"),(2,"author,big","big")]; R=defaultdict(dict); W=defaultdict(dict)
        with PPE4() as p:
            for (v,h,s,m),o,n in p.map(job,[x+(m,) for x in VS for m in ROUNDS]): R[v,h,s][m]=o; W[v,h,s][m]=n
        for x in VS: print(row(f"v{x[0]}, {x[1]} setting, {x[2]} learning set",R[x]),"| learned words",list(W[x].values()),flush=True)
