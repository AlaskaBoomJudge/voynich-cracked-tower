from mp import *; from multiprocessing import Pool
BO=D["B"]; mapw=lambda L,f:[[f(w) for w in x] for x in L]
SIG=[c for c,_ in collections.Counter("".join(fl(V))).most_common()]
def variants(L,sig,p,seed):
    """signs in sig get a second shape, used at random with chance p, and are read as different signs"""
    r=random.Random(seed); new={c:chr(0x3b1+i) for i,c in enumerate(sig)}; return mapw(L,lambda w:"".join(new[c] if c in new and r.random()<p else c for c in w))
def confuse(L,n,seed):
    r=random.Random(seed); s=SIG[:16]; r.shuffle(s); m={s[2*i]:s[2*i+1] for i in range(n)}; return mapw(L,lambda w:"".join(m.get(c,c) for c in w))
def tr(a,b): t=str.maketrans(a,b); return lambda w:w.translate(t)
MG={"as it is":lambda w:w,"e-runs = one e":lambda w:re.sub("e+","e",w),"i-runs = one i":lambda w:re.sub("i+","i",w),"k=t p=f":tr("kpKP","tfTF"),"all tall signs same":tr("kpfKPF","tttTTT"),"ch=sh":tr("S","C"),"a=o":tr("a","o"),"r=l":tr("r","l"),"o left out":lambda w:w.replace("o","") or "o",
"tall+ch/sh+e+i all":lambda w:re.sub("i+","i",re.sub("e+","e",w.translate(str.maketrans("kpfKPFS","tttTTTC"))))}
def make(a):
    k,n,x=a
    if k=="MERGE": return mapw(VOY[n] if n in VOY else D["LA"][n[2:]],MG[x])
    b=BO[n]; nf=int(k); L=lambda f=0.:dress(b,nf,41+nf,f)
    if x=="clean": return L()
    t,p=x.split(); p=float(p)
    if t=="filler": return L(p)
    if t=="spaces": return spaces(L(),p,5)
    if t=="var3": return variants(L(),SIG[1:4],p,6)
    if t=="varall": return variants(L(),SIG[:12],p,6)
    if t=="confuse": return confuse(L(),int(p),7)
def job(a): z,K=score(make(a),seed=77); return a,z,K
if __name__=="__main__":
    X=["clean","filler .35","filler .5","spaces .1","spaces .2","spaces .35"]
    J=[(k,n,x) for k in("1","7") for x in X for n in BO]+[("1",n,x) for x in("var3 .5","varall .5","varall .15","confuse 4","confuse 8") for n in BO]
    J+=[("MERGE",n,x) for x in MG for n in("ZL23","IT23","LAZL0","LAZL1","LAZL2","LAIT0","LAIT1")]
    G=collections.defaultdict(list)
    with Pool(5) as p:
        for a,z,K in p.imap(job,J,chunksize=1): G[a[0],a[2]].append((a[1],z,K))
    for (k,x),v in G.items():
        g=[z[1] for _,z,_ in v]; q=[z[0] for _,z,_ in v]; print(f"{k:6s} {x:20s} grp "+" ".join(f"{y:5.1f}" for y in g)+" | rep "+" ".join(f"{y:5.1f}" for y in q)+(f" | grp>3 {sum(y>3 for y in g)} <2 {sum(y<2 for y in g)}; rep<2.8 {sum(y<2.8 for y in q)}; both {sum(a<2 and b<2.8 for a,b in zip(g,q))}" if k!="MERGE" else "")+" | alt "+" ".join(f"{z[2]:.1f}" for _,z,_ in v)+f" K{v[0][2]}")
