"""Part 3: can slots of a number system be told from slots of strict spelling?"""
from texts import *; from slots import Slots,Chain,mi; from gem import sums; from multiprocessing import Pool
M=["a dependence","b evenness","c empty/digit","d missing pairs","e fill (log10)","f gain on chain","g even, running"]
def meas(a):
    n,kind,half,W=a; rng=np.random.default_rng(3); c=Counter(W); ty=sorted(c); ty=[ty[i] for i in rng.permutation(len(ty))][:2400]; h=len(ty)//2; m=Slots(ty[:h]).best(rng,starts=3); te=ty[h:]
    V=[(w,m.viterbi(w)) for w in ty]; V=[x for x in V if x[1]]; D=np.array([[m.ids[f] for f in v] for _,v in V]); cw=np.array([c[w] for w,_ in V],float); use=[k for k in range(m.K) if len(set(D[:,k]))>1]; ev=[];ek=[];em=[]
    H=lambda p:2**-(p[p>0]*np.log2(p[p>0])).sum()
    for k in use:
        x=np.bincount(D[:,k]).astype(float); q=(x>0).sum(); ev.append(H(x/x.sum())/q); y=np.bincount(D[:,k],cw); ek.append(H(y/y.sum())/q); em.append(x[0]/(x[1:].sum()/max(1,q-1 if x[0] else q)))
    dep=0;ent=0;mis=tot=0
    for i in range(len(use)):
        x=np.bincount(D[:,use[i]]).astype(float); ent+=np.log2(H(x/x.sum()))
        for j in range(i):
            A,B=D[:,use[j]],D[:,use[i]]; dep+=mi(A,B)-np.mean([mi(A,rng.permutation(B)) for _ in range(5)])
            if j==i-1:
                a_=np.unique(A,return_inverse=True)[1]; b_=np.unique(B,return_inverse=True)[1]; O=np.zeros((a_.max()+1,b_.max()+1)); np.add.at(O,(a_,b_),1); E=O.sum(1,keepdims=True)*O.sum(0)/O.sum(); g=E>=5; tot+=g.sum(); mis+=(O[g]<E[g]/5).sum()
    ch=Chain(ty[:h]); return n,kind,half,[dep/max(ent,1e-9),np.mean(ev),np.log10(np.mean(em)+.01),mis/max(tot,1),np.log10(len(V)/m.capacity(rng)),np.mean([ch.bits(w)-m.bits(w) for w in te]),np.mean(ek)],len(V)/len(ty),[len(d) for d in m.forms]
def invented(seed):
    r=np.random.default_rng(seed); S="abcdefghijklmnop"; F=[]
    for k in range(4):
        own=r.choice(list(S),5,replace=False); d={""}
        while len(d)<10: d.add("".join(r.choice(own,r.integers(1,4))))
        F.append([""]+sorted(d-{""},key=lambda _:r.random()))
    return lambda n:"".join(F[k][int(z)] for k,z in enumerate("%04d"%n)) or F[3][1]
def corp():
    G=sums(); la=book("latin_platearius_practica"); pos=defaultdict(list); r=np.random.default_rng(2)
    for i,w in enumerate(la[:9999]): pos[w].append(i+1)
    msg=[w for w in la[10000:40000] if w in pos][:10500]; places=[int(r.choice(pos[w])) for w in msg]
    NUM=[("1 to 2400",0,list(range(1,2401))),("natural",1,nat(10500,1)),("Hebrew sums",0,G["Hebrew"][1]),("Latin sums",1,G["Latin tens"][1]),("book places",0,places),("Latin plain sums",1,G["Latin plain"][1])]; J=[]
    for n,h,x in NUM:
        for k,f in(("Hebrew",heb),("Greek",grk),("Roman",roman),("invented",invented(5+h))): J.append((f"{n}, {k}","num",h,[f(i) for i in x]))
    v={h:[w for _,L in P for l in L for w in l] for h,P in voy().items()}; ko=korean(); g=german(); he=hebrew()
    J+=[("Latin herbal","not",0,la[:10500]),("German","not",1,g[:10500]),("Hebrew","not",0,he[:10500]),("Castilian","not",1,book("castilian_chirino_espejo_menor_dano_medicina")[:10500]),("Italian","not",0,book("italianmed_libro_di_cucina_sec14_frati_casanatense")[:10500]),
        ("Korean syllables, gospel","not",0,ko[:10500]),("Korean syllables, later","not",1,ko[-10500:]),("Chain of Latin","not",0,chain(la[:10500],10500,1)),("Chain of German","not",1,chain(g[:10500],10500,1)),("Chain of Voynich 3","not",0,chain(v["3"],10500,1)),("Chain of Voynich 1","not",1,chain(v["1"],10500,1)),
        ("Self-citation 1","not",0,rd(SELF)[:10500]),("Self-citation 2","not",1,rd(SELF.replace("seed1","seed2"))[:10500]),("Naibbe","not",0,rd("recut/texts/naibbe.txt")[:10500]),("Naibbe, last part","not",1,rd("recut/texts/naibbe.txt")[-10500:])]
    return J,[("VOYNICH "+h,"?",2,v[h]) for h in v]
def cut(x,y):
    best=None
    for t in sorted(set(x)):
        for s in(1,-1):
            p=s*x>=s*t; a=(p[y].mean()+(~p[~y]).mean())/2
            if best is None or a>best[0]: best=(a,t,s)
    a,t,s=best; o=x[~(s*x>=s*t)]; o=max(o) if s>0 else min(o); return (t+o)/2,s
if __name__=="__main__":
    J,Vj=corp(); 
    with Pool(int(sys.argv[1])) as p: R=p.map(meas,J,chunksize=1); show=lambda r:print(f"{r[0]:<28}{r[1]:<4}{r[2]} "+" ".join(f"{x:>15.2f}" for x in r[3])+f"  parsed {r[4]:.2f} {r[5]}",flush=True); print(" "*34+" ".join(f"{m:>15}" for m in M)); [show(r) for r in R]
    X=np.array([r[3] for r in R]); y=np.array([r[1]=="num" for r in R]); hf=np.array([r[2] for r in R]); good={}; print("\nHeld-out sorting (mean of the two classes)")
    for i,m in enumerate(M):
        ok=np.zeros(len(R),bool)
        for h in(0,1): t,s=cut(X[hf==h,i],y[hf==h]); q=hf!=h; ok[q]=(s*X[q,i]>=s*t)==y[q]
        a=(ok[y].mean()+ok[~y].mean())/2; t,s=cut(X[:,i],y); print(f"{m:<18}{100*a:.0f}%  numbers {100*ok[y].mean():.0f}% not {100*ok[~y].mean():.0f}% | cut {t:.2f}, numbers {'above' if s>0 else 'below'} | wrong: {[r[0] for r,o in zip(R,ok) if not o]}")
        if a>=.8: good[i]=(t,s)
    if len(sys.argv)>2:
        with Pool(3) as p: Q=p.map(meas,Vj)
        for r in Q: show(r); print("   says number:",{M[i]:bool(s*r[3][i]>=s*t) for i,(t,s) in good.items()})
