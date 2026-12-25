"""Part 1: how well do letter-numeral slots fit?"""
from texts import *; from multiprocessing import Pool; import random,time
class A:
    """each unit in one slot. kind: (list of slot sizes, repeat slot or None, lead)"""
    def __init__(s,W,wt,caps,rep,lead,maxu,rng): s.W,s.wt,s.caps,s.rep,s.lead,s.maxu,s.rng=W,np.array(wt),caps,rep,lead,maxu,rng; s.K=len(caps)
    def tok(s,w,mg):
        o=[];i=0
        while i<len(w):
            for L in range(min(5,len(w)-i),0,-1):
                if L==1 or w[i:i+L] in mg: o.append(w[i:i+L]); i+=L; break
        return o
    def build(s,mg):
        T=[s.tok(w,mg) for w in s.W]; c=Counter()
        for t,x in zip(T,s.wt):
            for u in set(t): c[u]+=x
        s.U=[u for u,_ in c.most_common()]; s.ix={u:i for i,u in enumerate(s.U)}; n=len(s.U); L=max(map(len,T))
        s.M=np.full((len(T),L+1),n); 
        for r,t in enumerate(T): s.M[r,:len(t)]=[s.ix[u] for u in t]
        s.rows=[np.nonzero((s.M==i).any(1))[0] for i in range(n)]; s.T=T
    def ok(s,R,sl):
        M=s.M[R]; S=sl[M]; pad=M[:,1:]==len(s.U); g=pad|((S[:,1:]>S[:,:-1])&(S[:,:-1]>=0)&(S[:,1:]>=0))
        if s.rep is not None: g|=(M[:,1:]==M[:,:-1])&(S[:,1:]==s.rep)&(S[:,:-1]==s.rep)
        rest=g[:,1:].all(1)&(S[:,1]>=0); return g.all(1)&(S[:,0]>=0), rest
    def total(s,a,b):
        v=s.wt[a].sum()
        if s.lead: z=np.bincount(s.M[:,0],(~a&b)*s.wt,len(s.U)+1); s.lset=np.argsort(-z)[:s.lead]; v+=z[s.lset].sum()
        return v
    def climb(s,sl,todo=None,sweeps=6):
        all_=np.arange(len(s.W)); a,b=s.ok(all_,sl); v=s.total(a,b)
        for sw in range(sweeps):
            v0=v; Q=list(todo if todo is not None and sw==0 else range(min(len(s.U),s.maxu+8))); s.rng.shuffle(Q)
            for u in Q:
                for k in range(-1,s.K):
                    old=sl[u]
                    if k==old: continue
                    ch=[(u,k)]
                    if k<0 and (sl[:-1]>=0).sum()<=s.maxu: continue
                    if k>=0:
                        mem=np.nonzero(sl[:-1]==k)[0]
                        if len(mem)>=s.caps[k]: ch.append((mem[-1] if s.rng.random()<.7 else s.rng.choice(list(mem)),old))
                        elif old<0 and (sl[:-1]>=0).sum()>=s.maxu: continue
                    keep=[(x,sl[x]) for x,_ in ch]
                    for x,y in ch: sl[x]=y
                    R=s.rows[u] if len(ch)==1 else np.union1d(s.rows[u],s.rows[ch[1][0]]); na,nb=s.ok(R,sl); oa,ob=a[R].copy(),b[R].copy(); a[R]=na; b[R]=nb; w=s.total(a,b)
                    if w>v+1e-12: v=w
                    else:
                        a[R]=oa; b[R]=ob
                        for x,y in keep: sl[x]=y
            if v<=v0+1e-9: break
        return v,sl
    def init(s):
        n=len(s.U); p=np.zeros(n); c=np.zeros(n)
        for t,x in zip(s.T,s.wt):
            for j,u in enumerate(t): p[s.ix[u]]+=x*(j+.5)/len(t); c[s.ix[u]]+=x
        p=p/c+np.array([s.rng.gauss(0,.2) for _ in range(n)]); sl=np.full(n+1,-1); room=list(s.caps); tot=0
        for u in range(n):
            if tot>=s.maxu: break
            q=sorted(range(s.K),key=lambda k:abs(p[u]-(k+.5)/s.K))
            for k in q:
                if room[k]: sl[u]=k; room[k]-=1; tot+=1; break
        return sl
    def fit(s,starts=8,rounds=12):
        mg=set(); s.build(mg); B=max((s.climb(s.init()) for _ in range(starts)),key=lambda z:z[0]); v,sl=B; sl=sl.copy(); nm=dict(zip(s.U,sl))
        for _ in range(rounds):
            c=Counter()
            for t,x in zip(s.T,s.wt):
                for i in range(len(t)-1): c[t[i]+t[i+1]]+=x
            best=None
            for g,_ in c.most_common(30):
                if len(g)>5: continue
                s.build(mg|{g}); z=np.array([nm.get(u,-1) for u in s.U]+[-1]); q,z=s.climb(z,todo=[s.ix[g]] if g in s.ix else None,sweeps=1)
                if best is None or q>best[0]: best=(q,g,z.copy(),list(s.U))
            if best is None or best[0]<v+.003: break
            mg=mg|{best[1]}; s.build(mg); v,sl=s.climb(best[2],sweeps=4); nm=dict(zip(s.U,sl))
        s.build(mg); z=np.array([nm.get(u,-1) for u in s.U]+[-1]); a,b=s.ok(np.arange(len(s.W)),z); s.total(a,b); s.leadset={s.U[i] for i in s.lset} if s.lead else set(); s.mg=mg; s.nm={u:k for u,k in nm.items() if k>=0}; s.v=v; return s
    def obeys(s,w):
        t=s.tok(w,s.mg); 
        def g(t):
            k=[s.nm.get(u,-1) for u in t]; return bool(t) and min(k)>=0 and all(y>x or (x==y==s.rep and p==q) for x,y,p,q in zip(k,k[1:],t,t[1:]))
        return g(t) or (t[0] in s.leadset and g(t[1:]))
    def desc(s): return [[u for u in s.nm if s.nm[u]==k] for k in range(s.K)]+([sorted(s.leadset)] if s.lead else [])
class B:
    """K slots, each empty or one of D forms of 1-4 signs"""
    def __init__(s,W,wt,K,rng,D=9): s.W,s.wt,s.K,s.rng,s.D=W,wt,K,rng,D
    def reach(s,F,w,rev=False):
        n=len(w); r={n if rev else 0}
        for f in (F[::-1] if rev else F):
            q=set(r)
            for a in r:
                for L in range(1,5):
                    if rev:
                        if a-L>=0 and w[a-L:a] in f: q.add(a-L)
                    elif a+L<=n and w[a:a+L] in f: q.add(a+L)
            r=q
        return r
    def cover(s,F): return sum(x for w,x in zip(s.W,s.wt) if len(w) in s.reach(F,w))
    def step(s,F,k):
        C=[];c=defaultdict(float)
        for w,x in zip(s.W,s.wt):
            P=s.reach(F[:k],w); Q=s.reach(F[k+1:],w,True)
            if P&Q: continue
            f={w[a:b] for a in P for b in Q if 0<b-a<5}
            if f: 
                C.append((x,f)); 
                for g in f: c[g]+=x
        S=set()
        while len(S)<s.D and c:
            g=max(c,key=c.get)
            if c[g]<=1e-12: break
            S.add(g); D=[]
            for x,f in C:
                if g in f:
                    for h in f: c[h]-=x
                else: D.append((x,f))
            C=D
        F[k]=S
    def fit(s,starts=8):
        best=(-1,None)
        for q in range(starts):
            F=[Counter() for _ in range(s.K)]
            for w,x in zip(s.W,s.wt):
                e=[0]+sorted(min(len(w),max(0,round(len(w)*(k+s.rng.gauss(0,.4))/s.K))) for k in range(1,s.K))+[len(w)]
                for k in range(s.K):
                    f=w[e[k]:e[k+1]]
                    if 0<len(f)<5: F[k][f]+=x
            F=[{f for f,_ in c.most_common(s.D)} for c in F]; v=0
            for it in range(12):
                o=list(range(s.K)); s.rng.shuffle(o)
                for k in o: s.step(F,k)
                z=s.cover(F)
                if z<=v+1e-6: break
                v=z
            if v>best[0]: best=(v,[set(f) for f in F])
            if v>.9999: break
        s.v,s.F=best; return s
    def obeys(s,w): return len(w) in s.reach(s.F,w)
    def desc(s): return [sorted(f) for f in s.F]
VAR={"A1 Greek":("A",[9,9,9],None,0,27),"A2 Hebrew":("A",[1,3,9,9],0,0,22),"A3 Heb+thous":("A",[1,3,9,9],0,9,22),
 **{f"A4 free{k}":("A",[99]*k,None,0,40) for k in(3,4,6,8)},"B3":("B",3),"B4":("B",4),"B5":("B",5)}
def job(a):
    name,words,v,sp=a; rng=random.Random(sp); c=Counter(words); ty=sorted(c); rng.shuffle(ty); tr,te=ty[::2],ty[1::2]; n=sum(c[w] for w in tr); wt=[.5*c[w]/n+.5/len(tr) for w in tr]; q=VAR[v]
    m=A(tr,wt,*q[1:],rng).fit() if q[0]=="A" else B(tr,wt,q[1],rng).fit()
    o={w:m.obeys(w) for w in te}; tk=lambda S:sum(c[w]*o[w] for w in S)/max(1,sum(c[w] for w in S))
    return name,v,sp,m.v,np.mean([o[w] for w in te]),tk(te),tk([w for w in te if len(w)>3]),m.desc()
def corpora():
    V=voy(); w={h:[x for _,L in V[h] for l in L for x in l] for h in V}; N=10500; r=random.Random(3); J={}
    J["Hebrew 1-999"]=[heb(i) for i in range(1,1000)]; J["Hebrew 1-9999"]=[heb(i) for i in range(1,10000,3)]; J["Greek 1-999"]=[grk(i) for i in range(1,1000)]; J["Greek 1-9999"]=[grk(i) for i in range(1,10000,3)]; J["Roman 1-999"]=[roman(i) for i in range(1,1000)]
    J["Hebrew text"]=hebrew()[:N]; J["Latin herbal"]=book("latin_herbarium_egerton747")[2000:2000+N]; J["German gospel"]=german()[:N]; J["Naibbe"]=rd("recut/texts/naibbe.txt")[:N]; J["Self-citation"]=rd(SELF)[:N]
    for h in w: J[f"Chain of {h}"]=chain(w[h],len(w[h]),int(h))
    for h in w: J[f"Shuffled signs {h}"]=["".join(r.sample(x,len(x))) for x in w[h]]
    for h in w: J[f"VOYNICH {h}"]=w[h]
    return J
if __name__=="__main__":
    C=corpora(); want=sys.argv[1]; names=[n for n in C if ("VOY" in n)==(want=="voynich")]; J=[(n,C[n],v,sp) for n in names for v in VAR for sp in(1,2)]; t=time.time(); R=defaultdict(list)
    with Pool(3) as p:
        for r in p.imap_unordered(job,J): R[r[0],r[1]].append(r); print(*r[:7],r[7] if "VOY" in r[0] else "",round(time.time()-t),file=sys.stderr,flush=True)
    for k,lab in((4,"distinct unseen words"),(5,"unseen running words"),(6,"unseen running words of 4+ signs")):
        print("\nShare obeying,",lab,"\n"+" "*20+"".join(f"{v:>13}" for v in VAR))
        for n in names: print(f"{n:<20}"+"".join(f"{100*np.mean([r[k] for r in R[n,v]]):>13.0f}" for v in VAR))
