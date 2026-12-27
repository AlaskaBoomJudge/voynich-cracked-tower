"""Planted worlds on shuffled Voynich words (same layout), read by my line-distance test AND by the claimant's own tests.
python b_known.py cal | run N"""
import sys; sys.path[:0]=["jumpslide/attack","jumpslide"]
from core import *; import run as R, pickle; from concurrent.futures import ProcessPoolExecutor as PPE
P0=load("ZL"); SEQ=[n for g in G.values() for s in g.values() for n in s if n in P0]; LONG=R.LONG
MOD={g:Counter() for g in G}
for n,L in P0.items():
    for ws,_,_,_ in L: MOD[BL[n][0]].update(w for w in ws if "?" not in w)
RATE={g:(lambda a:np.log((a[:,0]+1)/(a[:,1]+1)))(sum(cch(w)*k for w,k in c.items())) for g,c in MOD.items()}
def respell(w,pr,r):
    """choose every one of the six choices anew with chances pr"""
    q=w[:2]=="qo"; o=w[0]=="o"
    if q or o: w=("qo" if r.random()<pr[5] else "o")+w[2 if q else 1:]
    if w.endswith("aiin") or w.endswith("ain"): w=re.sub("ai+n$","aiin" if r.random()<pr[2] else "ain",w)
    z=list(re.sub("e+","e",w)); out=[]
    for i,c in enumerate(z):
        if c in "kt": c="k" if r.random()<pr[0] else "t"
        elif c in "CS": c="C" if r.random()<pr[1] else "S"
        elif c in "oa" and i and z[i-1] in TALL and not(c=="a" and i+1<len(z) and z[i+1] in "i"): c="o" if r.random()<pr[3] else "a"
        elif c=="e": c="e" if r.random()<pr[4] else "ee"
        out.append(c)
    return "".join(out)
def plant(kind,s,k,lam=25):
    """kind: page side leaf sheet para random(a new key at any line, chance 1/lam, also across the turn) drift(smooth) none; a+b = both; carry of random and drift runs through the sheet"""
    r=np.random.default_rng([k,R.zlib_(f"{kind}{s}{lam}")]); o={}; pool={g:r.permutation([w for n in SEQ if BL[n][0]==g for ws,_,_,_ in P0[n] for w in ws if "?" not in w]).tolist() for g in G}; key={}; new=lambda a=s:r.normal(0,a,6); st=new(); old=None; ks=kind.split("+"); a=s/len(ks)**.5
    for n in SEQ:
        g=BL[n][0]; u=R.UNIT[n]; o[n]=[]
        if BL[n]!=old: st=new(a); old=BL[n]
        for ws,p,i,top in P0[n]:
            if "random" in ks and r.random()<1/lam: st=new(a)
            if "drift" in ks: e=np.exp(-1/lam); st=e*st+(1-e*e)**.5*new(a)
            d=np.zeros(6)
            for q in ks:
                if q in("random","drift"): d=d+st
                elif q!="none": d=d+key.setdefault((q,)+((n,p) if q=="para" else (u[q],)),new(a))
            pr=1/(1+np.exp(-(RATE[g]+d))); o[n].append(([respell(pool[g].pop() if pool[g] else "Cey",pr,r) for _ in ws],p,i,top))
    return o
def wordcode(k):
    """a real book, every word swapped for one fixed Voynich word of the same rank in that section: ONE table, nothing else"""
    W=R.words(R.OKB[k%len(R.OKB)]); r=np.random.default_rng([k,77]); at=int(r.integers(len(W)-R.NEED)); o={}
    for g in G:
        ns=[n for n in SEQ if BL[n][0]==g]; N=sum(len(l[0]) for n in ns for l in P0[n]); X=W[at:at+N]; V=[w for w,_ in MOD[g].most_common()]; tab={w:V[i] if i<len(V) else V[int(r.integers(len(V)//3,len(V)))] for i,(w,_) in enumerate(Counter(X).most_common())}; X=iter(X)
        for n in ns: o[n]=[([tab[next(X)] for _ in ws],p,i,t) for ws,p,i,t in P0[n]]
        at+=N
    return o
SEC=[None]+list(G)
def blocks(t):
    W=t.pieces(5); o={}
    for g in G:
        K=5 if g in LONG else 2; q=[]
        for s,ns in G[g].items():
            u={R.UNIT[n]["pos"]:n for n in ns if n in W and R.UNIT[n]["ok"]}; A=R.Acc()
            for n in ns:
                if n in W: [A.add("in",float(W[n][0][i]@W[n][0][i+1]),W[n][1][i]*W[n][1][i+1]) for i in range(K-1)]
            for a,c in(("af","ab"),("bf","bb")):
                if a in u and c in u: A.add("t",float(W[u[a]][0][-1]@W[u[c]][0][0]),W[u[a]][1][-1]*W[u[c]][1][0])
            if "t" in A: q.append((s,(A.r("in")-A.r("t"))*1e3,1/(1/A["in"][1]+1/A["t"][1])**.5))
        o[g]=q
    return o
def allp(P,seed=0,theirs=True):
    rng=np.random.default_rng(seed); D=acc(P,"choices"); L={s:d for s,d in D.items() if s[0] in LONG}; o={}
    for g in SEC: 
        nm=g[:8] if g else "all"; o["my turn "+nm]=test(*diff(D,"in","turn",g)[:2],rng,1000); o["my par "+nm]=test(*diff(D,"same","diff",g)[:2],rng,1000); o["my otherpar-turn "+nm]=test(*diff(D,"diff","turn",g)[:2],rng,1000)
    o["my fade"]=test(*diff(L,"in","in",None,(0,1),(3,4,5))[:2],rng); o["my far fade"]=test(*diff(L,"in","in",None,(2,),(4,5))[:2],rng); o["in"]=sum(np.nansum(d["in"][:,0]) for d in D.values())/sum(d["in"][:,1].sum() for d in D.values())*1e3
    if theirs:
        t=R.Text({n:[(l[0],l[3]) for l in L_] for n,L_ in P.items()}); x=R.tests(t,seed,300,ks=(5,)); o["C"]={k:v*1e3 for k,v in x["C"].items()}
        for a,c in(("their turn","jump turn"),("their side","u side"),("their sheet","u sheet"),("their page","u page"),("their t4 in","t4 inside"),("their t4 together","t4 together")): o[a]=x[c]
        o["their fade"]=(x["fade5"]["stat"]*1e3,x["fade5"]["p"]); o["curve"]=x["fade5"]["c"]*1e3; o["const"]=x["fade5"]["const"]
        for g,q in blocks(t).items(): o["their turn "+g[:8]]=R.flip([a for _,a,_ in q],[a for *_,a in q],rng,1000) if len(q)>2 else (np.nan,1.)
    return o
def job(a):
    lab,sp,k=a; return lab,allp(wordcode(k) if sp[0]=="word" else plant(*sp[:2],k,*sp[2:]),k)
if __name__=="__main__":
    v=allp(P0)
    if sys.argv[1]=="cal":
        print("ZL",v["in"],v["C"]["page"],v["curve"]); J=[((x,s),(x,s),k) for x in("page","sheet") for s in(.3,.45,.6) for k in range(4)]+[(("word",0),("word",),k) for k in range(5)]; N=0
    else:
        N=int(sys.argv[2]); S=float(sys.argv[3]); KI={"no key":("none",0),"key per page":("page",S),"key per page, half":("page",S/2**.5),"key per side":("side",S),"key per sheet":("sheet",S),"key per paragraph":("para",S),"new key at random lines, 1 in 25":("random",S,25),"smooth drift, 25 lines":("drift",S,25),"sheet key + page key":("sheet+page",S),"sheet key + random lines":("sheet+random",S,25),"sheet key + smooth drift":("sheet+drift",S,25),"sheet+page+random":("sheet+page+random",S,25),"sheet+side+random":("sheet+side+random",S,25),"book, one word table":("word",)}
        J=[(l,s,k) for k in range(N) for l,s in KI.items()]
    Q=defaultdict(list)
    with PPE(5) as p:
        for l,o in p.map(job,J): Q[l].append(o)
    pickle.dump((v,dict(Q)),open("jumpslide/attack/b.pkl","wb"))
    if not N:
        for l,q in Q.items(): print(l,"in",np.mean([o["in"] for o in q]).round(2),"their page",np.mean([o["C"]["page"] for o in q]).round(2),"curve",np.mean([o["curve"] for o in q],0).round(2))
