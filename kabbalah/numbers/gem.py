"""Part 2: words replaced by letter sums, written as numbers, measured against the known facts"""
from texts import *; from shape import B; import random,time; from multiprocessing import Pool
from difflib import SequenceMatcher; from functools import lru_cache
def mib(a,b):
    a=np.unique(a,return_inverse=True)[1]; b=np.unique(b,return_inverse=True)[1]; N=len(a); h=lambda c:-(c[c>0]/N*np.log2(c[c>0]/N)).sum(); return h(np.bincount(a).astype(float))+h(np.bincount(b).astype(float))-h(np.bincount(a*(b.max()+1)+b).astype(float))
@lru_cache(None)
def sim(a,b): return SequenceMatcher(None,a,b,False).ratio()
def pour(P,ws):
    o=[];i=0
    for n,L in P:
        q=[]
        for l in L: q.append([ws[(i+j)%len(ws)] for j in range(len(l))]); i+=len(l)
        o.append((n,q))
    return o
def pages_shuffled(P,rng):
    o=[]
    for n,L in P:
        w=[x for l in L for x in l]; w=[w[i] for i in rng.permutation(len(w))]; o+=pour([(n,L)],w)
    return o
def signs(ws): return Counter(c for w in ws for c in w)
def js(a,b):
    k=sorted(set(a)|set(b)); p=np.array([a[x] for x in k],float); q=np.array([b[x] for x in k],float); p/=p.sum(); q/=q.sum(); m=(p+q)/2; f=lambda x:(x[x>0]*np.log2(x[x>0]/m[x>0])).sum(); return (f(p)+f(q))/2
NAMES=["1 order in word","2 signs for 99%","3 look-alike","4 length","5 spread","6 distinct","7 top 100","8 Zipf slope","9 word order","10 join in line","11 join over end","12 line start","13 line end","14 near alike","15 doubled %","16 doubled/chance","17 page spelling","18 drift w. dist"]
def facts(P,seed=1,K=6):
    rng=np.random.default_rng(seed); W=[w for _,L in P for l in L for w in l]; c=Counter(W); n=len(W); r=[]
    q=Counter()
    for w,m in c.items():
        for i in range(len(w)):
            for j in range(i): 
                if w[i]!=w[j]: q[w[j],w[i]]+=m
    r.append(sum(max(v,q[b,a]) for (a,b),v in q.items() if a<b or (b,a) not in q)/max(1,sum(q.values())))
    s=np.array(sorted(signs(W).values())[::-1],float); r.append(int((np.cumsum(s)/s.sum()<.99).sum()+1))
    ty=set(c); D=defaultdict(int)
    for w in ty:
        for i in range(len(w)+1): D[w[:i]+"*"+w[i:]]+=1   # insertion into w
        for k in {w[:i]+"_"+w[i+1:] for i in range(len(w))}: D[k]+=1
    longer=set()
    for w in ty:
        for i in range(len(w)):
            v=w[:i]+w[i+1:]
            if v in ty: longer.add(v)
    alone=[w for w in ty if w not in longer and not(any(D[w[:i]+"_"+w[i+1:]]>1 for i in range(len(w))) or any(w[:i]+w[i+1:] in ty for i in range(len(w)) if len(w)>1))]
    r.append(1-len(alone)/len(ty)); ln=np.array([len(w) for w in W]); r+= [ln.mean(),ln.std(),len(ty)]
    f=np.array(sorted(c.values())[::-1],float); r.append(f[:100].sum()/n); k=min(300,len(f)); r.append(np.polyfit(np.log(np.arange(1,k+1)),np.log(f[:k]),1)[0])
    top={w for w,_ in c.most_common(300)}
    def order(P):
        A=[];B_=[];a=[];b=[];x=[];y=[];s0=[];s1=[];e0=[];e1=[];S=[];db=0;np_=0;prev=None
        for _,L in P:
            w=[z for l in L for z in l]
            for u,v in zip(w,w[1:]): A.append(u if u in top else "#"); B_.append(v if v in top else "#"); S.append(sim(u,v) if u!=v else 1); db+=u==v; np_+=1
            for i,l in enumerate(L):
                for u,v in zip(l,l[1:]): a.append(u[-1]); b.append(v[0])
                if i and l and L[i-1]: x.append(L[i-1][-1][-1]); y.append(l[0][0])
                for j,z in enumerate(l): s0.append(z[0]); s1.append(int(j==0)); e0.append(z[-1]); e1.append(int(j==len(l)-1))
        return np.array([mib(A,B_),mib(a,b),mib(x,y),mib(s0,s1),mib(e0,e1),np.mean(S),db/np_])
    t=order(P); H=np.array([order(pages_shuffled(P,rng)) for _ in range(K)]); h=H.mean(0); d=t-h; r+=list(d[:5])+[d[5],100*t[6],t[6]/max(h[6],1e-9)]
    pg=[[w for l in L for w in l] for _,L in P]; pg=[p for p in pg if len(p)>=40]; sg=[signs(p) for p in pg]; m=len(pg); J=np.array([[js(sg[i],sg[j]) if i<j else 0 for j in range(m)] for i in range(m)]); iu=np.triu_indices(m,1); x=J[iu]
    Z=[]
    for _ in range(3):
        al=[w for p in pg for w in p]; al=[al[i] for i in rng.permutation(len(al))]; i=0; g=[]
        for p in pg: g.append(signs(al[i:i+len(p)])); i+=len(p)
        Z.append(np.mean([js(g[a],g[b]) for a,b in zip(*iu)]))
    r.append(x.mean()/np.mean(Z)); rk=lambda v:np.argsort(np.argsort(v)); r.append(np.corrcoef(rk(x),rk(iu[1]-iu[0]))[0,1]); return r
def notation(ws,seed=1):
    c=Counter(ws); rng=random.Random(seed); n=len(ws); m=B(list(c),[.5*v/n+.5/len(c) for v in c.values()],4,rng).fit(); u=[Counter() for _ in range(4)]
    for w,x in c.items():
        S=[(0,())]
        for f in m.F: S=[(a+L,t+(w[a:a+L],)) for a,t in S for L in range(5) if a+L<=len(w) and (L==0 or w[a:a+L] in f)]
        S=[t for a,t in S if a==len(w)]
        for t in S:
            for k in range(4): u[k][t[k]]+=x/len(S)
    D=[[f for f,_ in x.most_common()]+sorted((m.F[k]|{""})-set(x)) for k,x in enumerate(u)]; D=[(d+["?"]*10)[:10] for d in D]
    return D,(lambda v:"".join(D[k][int(z)] for k,z in enumerate("%04d"%(v%10000))) or D[3][0] or D[3][1])
def sums():
    N=12000; H=hebrew()[:N]; L=book("latin_herbarium_egerton747")[2000:2000+N]
    return {"Hebrew":(H,[sum(VAL[c] for c in w) for w in H]),"Latin plain":(L,[sum(LP.get(c,3) for c in w) for w in L]),"Latin tens":(L,[sum(LT.get(c,3) for c in w) for w in L])}
def job(a): n,h,P=a; return n,h,facts(P)
if __name__=="__main__":
    V=voy(); flat={h:[w for _,L in V[h] for l in L for w in l] for h in V}; J=[]; mode=sys.argv[1]
    if mode=="practice":
        for h in "123": J+=[("Voynich",h,V[h]),("Voynich, page shuffled",h,pages_shuffled(V[h],np.random.default_rng(7))),("Voynich, odd pages",h,V[h][::2]),("Voynich, even pages",h,V[h][1::2])]
    else:
        G=sums(); print("READING BACK")
        for n,(w,s) in G.items():
            d=defaultdict(Counter)
            for a,b in zip(w,s): d[b][a]+=1
            N=len(w); print(f"{n}: {len(set(w))} words on {len(d)} numbers, {len(set(w))/len(d):.1f} per number; largest number {max(s)}; right if always the commonest word: {100*sum(max(x.values()) for x in d.values())/N:.0f}%; words alone on their number: {100*np.mean([len(x)==1 for x in d.values()]):.0f}% of numbers; bits left open {sum(sum(x.values())/N*-sum(v/sum(x.values())*np.log2(v/sum(x.values())) for v in x.values()) for x in d.values()):.2f} of {-sum(v/N*np.log2(v/N) for v in Counter(w).values()):.2f}")
        for h in "123":
            m=len(flat[h]); D,vn=notation(flat[h]); print("\nVoynich-style digits, scribe",h,D,"| different words for 0-9999:",len({vn(i) for i in range(10000)})); add=lambda n,ws:J.append((n,h,pour(V[h],ws[:m])))
            J.append(("VOYNICH",h,V[h]))
            for g,(w,s) in G.items():
                for k,f in(("Hebrew no.",heb),("Roman no.",roman),("Voy. notation",vn)): add(f"{g} sums, {k}",[f(x) for x in s])
            z=nat(m,int(h)); [add(f"Random numbers, {k}",[f(x) for x in z]) for k,f in(("Hebrew no.",heb),("Roman no.",roman),("Voy. notation",vn))]
            add("Hebrew plain",G["Hebrew"][0]); add("Latin plain text",G["Latin plain"][0]); add("Letter chain",chain(flat[h],m,int(h))); add("Self-citation",rd(SELF))
    with Pool(int(sys.argv[2])) as p: R=p.map(job,J,chunksize=1)
    v={h:next(r for n,k,r in R if k==h and n.lower()=="voynich") for h in "123"}; lo=[];hi=[]
    for i in range(18):
        x=[v[h][i] for h in "123"]; a,b=min(x),max(x)
        if i==10: a,b=-9,.03
        elif i==0: a,b=1-(1-a)*1.5,1-(1-b)/1.5   # share of misplaced pairs widened
        else: a,b=(a/1.5 if a>0 else a*1.5),(b*1.5 if b>0 else b/1.5)
        lo.append(a);hi.append(b)
    print("\n"+" "*33+" ".join(f"{x.split()[0]:>6}" for x in NAMES)); print("; ".join(NAMES)); f=lambda x:f"{x:>6.0f}" if abs(x)>=100 else f"{x:>6.3f}" if abs(x)<1 else f"{x:>6.2f}"
    print(f"{'mark low':<33}"+" ".join(map(f,lo))+f"\n{'mark high':<33}"+" ".join(map(f,hi)))
    for n in dict.fromkeys(n for n,_,_ in R):
        for m,h,r in R:
            if m==n: ok=[a<=x<=b or i in(13,15) for i,(a,x,b) in enumerate(zip(lo,r,hi))]; print(f"{n+' '+h:<33}"+" ".join(map(f,r))+f" | met {sum(ok)-2} of 16; missed {[i+1 for i,o in enumerate(ok) if not o]}")
