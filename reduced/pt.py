import io,contextlib,sys,json,random,math,numpy as np
from collections import Counter,defaultdict
sys.path.insert(0,"endings")
with contextlib.redirect_stdout(io.StringIO()): exec(open("reduced/draft.py",encoding="utf8").read())
meta=j["meta"]; UP=lambda c:UN.get(c,c)
def rows(J): return [((meta[n].get("Q"),meta[n].get("B")),n,i,bool(t),l) for n,L in J["PG"] for i,(l,t,e) in enumerate(L)]
Vo=rows(j); La0=rows(json.load(open("tinyai/latin.json",encoding="utf8"))); 
# --- practice: Latin t (like k/t words' share) dressed as 9 on first lines, also c dressed as 8; same share as p,f of p+f+t+k there
s=lambda c,top:sum(w.count(c) for _,_,_,t,l in Vo if t==top for w in l); rate={top:(s("p",top)/(s("p",top)+s("t",top)),s("f",top)/(s("f",top)+s("k",top))) for top in(True,False)}; print("dressed share if p=t, f=k: first lines %.2f %.2f, other lines %.3f %.3f"%(*rate[True],*rate[False]))
rg=random.Random(6); La=[(a,n,i,t,[[("9" if c=="t" and rg.random()<rate[t][0] else "8" if c=="c" and rg.random()<rate[t][1] else c) for c in w] for w in l]) for a,n,i,t,l in La0]
def fit(T,fancy,plain,cands,inner=True):
    known=defaultdict(set)
    for a,n,i,t,l in T:
        if not t:
            for w in l: known["".join(w)].add(a)
    ok=lambda w,a:len(known.get(w,set())-{a})>0; out={}
    X=[(a,w) for a,n,i,t,l in T if t for k,w in enumerate(l) if (k>0 or not inner) and w.count(fancy)==1 and sum(w.count(x) for x in "pfPF98")==1]
    for c in cands: out[c]=np.mean([ok("".join(c if x==fancy else x for x in w),a) for a,w in X])
    out["dropped"]=np.mean([ok("".join(x for x in w if x!=fancy),a) for a,w in X])
    ref={c:np.mean([ok("".join(w),a) for a,n,i,t,l in T if t for k,w in enumerate(l) if (k>0 or not inner) and w.count(c)==1]) for c in plain}
    return len(X),out,ref
for nm,T,F_,pl,cd in(("Voynich p",Vo,"p","tk",[c for c in big if c not in "pfPF"]),("Voynich f",Vo,"f","tk",[c for c in big if c not in "pfPF"]),("Latin dressed t",La,"9","tc",[c for c in "etiausrnmcodlpbgfqvh"]),("Latin dressed c",La,"8","tc",[c for c in "etiausrnmcodlpbgfqvh"])):
    for inner in(True,False):
        n,o,r=fit(T,F_,pl,cd,inner); print(nm,"all first-line words" if not inner else "not first in line",n,"| best:"," ".join(f"{UP(c)} {100*v:.0f}%" for c,v in sorted(o.items(),key=lambda z:-z[1])[:7]),"| real ones on first lines:"," ".join(f"{c} {100*v:.0f}%" for c,v in r.items()))
# --- 2 first lines ordinary? word level and sign-pair level, inner words
def prs(ws,m):
    c=Counter()
    for w in ws: z=["^"]+[m.get(x,x) for x in w]+["$"]; c.update(zip(z,z[1:]))
    return c
def js(a,b):
    K=list(set(a)|set(b)); p=np.array([a[k] for k in K],float); q=np.array([b[k] for k in K],float); p/=p.sum(); q/=q.sum(); h=lambda x:-(x[x>0]*np.log2(x[x>0])).sum(); return h((p+q)/2)-(h(p)+h(q))/2
rn=np.random.default_rng(4)
def topdiff(T,m):
    X=[(t,w) for a,n,i,t,l in T for k,w in enumerate(l) if 0<k<len(l)-1]; lab=np.array([t for t,_ in X]); g=lambda q:js(prs([w for (_,w),z in zip(X,q) if z],m),prs([w for (_,w),z in zip(X,q) if not z],m)); return g(lab)-np.mean([g(rn.permutation(lab)) for _ in range(5)])
MT=dict(p="t",f="k",P="T",F="K"); MK=dict(p="k",f="t",P="K",F="T"); MTp={**MT,"S":"C","g":"m"}
u=topdiff(Vo,{}); lu=topdiff(La,{}); print("first line against the rest: Voynich %.4f -> T %.0f%%, K %.0f%%, p=f=t %.0f%%, p=f=k %.0f%% left"%(u,*[100*topdiff(Vo,m)/u for m in(MT,MK,dict(p="t",f="t",P="T",F="T"),dict(p="k",f="k",P="K",F="K"))])); print("   practice Latin %.4f -> right merge %.0f%%, swapped %.0f%% left"%(lu,100*topdiff(La,{"9":"t","8":"c"})/lu,100*topdiff(La,{"9":"c","8":"t"})/lu))
# --- 3 order
import run as EN
def order(m):
    P=[(n,["".join(m.get(c,c) for c in w) for w in l]) for _,n,_,_,l in Vo]; pg=defaultdict(list); [pg[n].append(l) for n,l in P]
    def rep(Q): c=Counter(x for L in Q.values() for l in L for x in zip(l,l[1:])); return sum(v-1 for v in c.values())
    def sh():
        o={}
        for n,L in pg.items(): w=[x for l in L for x in l]; rn.shuffle(w); it=iter(w); o[n]=[[next(it) for _ in l] for l in L]
        return o
    z=np.mean([rep(sh()) for _ in range(6)]); D=[(n,Counter(x for l in L for x in l)) for n,L in pg.items()]; g=defaultdict(list); [g[(meta[n].get("L"),meta[n].get("H"))].append(c) for n,c in D]
    same=0;ex=0
    for G in g.values():   # words kept to their page: pairs of equal words inside pages against pages of the same scribe and style
        N=[sum(c.values()) for c in G]; tot=Counter(); [tot.update(c) for c in G]; S=sum(N); ex+=sum(v*(v-1) for v in tot.values())*sum(a*(a-1) for a in N)/(S*(S-1)); same+=sum(v*(v-1) for c in G for v in c.values())
    T=[(n,[["" .join(m.get(c,c)) for c in w] for w in l] ) for _,n,_,_,l in Vo]; q=defaultdict(list); [q[n].append(l) for n,l in T]; e=EN.score(list(q.items()),R=20); return rep(pg)/z,same/ex,e[1]
print("order: repeated pairs over shuffle, words keeping to page, matching endings"); base=order({}); print("  usual",np.round(base,3))
for n,m in(("T",MT),("K",MK),("T+",MTp)): 
    Z=np.array([order(q) for q in(rnd({k:v for k,v in m.items()}) for _ in range(40)) if q]); print(" ",n,np.round(order(m),3),"random merges 5-95%",np.round(np.quantile(Z,[.05,.95],axis=0),3).tolist(),flush=True)
