import sys; sys.path[:0]=["numerals","pixels"]
from part2 import *
from scipy.stats import binom
def newwords(P,rng,m=None):
    W=flat(P); s=slow(P) if 0 else None; T=list(dict.fromkeys(w for w in W)); m=m or Slots([T[i] for i in rng.permutation(len(T))][:2000]).best(rng,(4,5,6,7),2)
    pg={};i=0
    for k,(n,L) in enumerate(P):
        for w in flat([(n,L)]): pg.setdefault(w,k)
    T=[w for w in T if m.viterbi(w)]; blk=np.array([pg[w]//3 for w in T]); out=[]
    v=[m.viterbi(w) for w in T]; ok=np.ones(len(T),bool)
    for k in range(m.K):
        x=np.unique([m.ids[a[k]] for a in v],return_inverse=True)[1]
        if np.bincount(x).max()>.95*len(x): continue
        def sh(): 
            y=x.copy()
            for b in np.unique(blk): i=np.nonzero(blk==b)[0]; y[i]=x[rng.permutation(i)]
            return kappa(y,ok,1)
        t=kappa(x,ok,1); S=[sh() for _ in range(40)]; out.append((t,t-np.mean(S),(t-np.mean(S))/np.std(S)))
    return sorted(out,key=lambda o:-o[1])
def pj(a):
    c,p,note,sd=a; V=voy(); L=V["23"]; sizes=[sum(len(l[0]) for l in q) for _,q in L]; o,_=encode(c,"latin",sizes,sd,p); P=pour(L,render(o,note,model())); s=slow(P); b,md,g=ssum(s); f=facts(P); return f"look-alike neighbours x{f['look']:.1f} "+f"{c} nearest share {p:.2f} {note}: strongest slot, words apart {LAGS}: "+" ".join(f"{x:.3f}" for x in b[:4])+f" | median slot {md:.3f} | largest page share {g:.3f} | best feature {s['feat'][0][0]:.3f} {s['feat'][0][1]}"
def shapej(a):
    n,T,K,cost=a; rng=np.random.default_rng(3); T=[T[i] for i in rng.permutation(len(T))][:2400]; h=len(T)//2; m=Slots(T[:h]).best(rng,K,2,cost); return n,cost,m.K,[len(d) for d in m.forms],np.mean([m.prob(w)>0 for w in T[h:]]),m.capacity(rng),sum(m.prob(w)>0 for w in T)
if __name__=="__main__":
    w=sys.argv[1]; rng=np.random.default_rng(11)
    if w=="power":
        with Pool(4) as p:
            for r in p.imap(pj,[(c,q,"voynote",1) for c in("c2","c3") for q in(0.05,.1,.2,.4,.7,1.)]+[(c,q,"roman",1) for c in("c2","c3") for q in(.1,.2,.4)]): print(r,flush=True)
    if w=="hand":
        import re as _r
        H={"q":lambda w:int("q" in w),"o at start":lambda w:int(w.lstrip("q")[:1]=="o"),"gallows":lambda w:next((ord(x) for x in w if x in "ktpfTKPF"),0),"bench":lambda w:next((ord(x) for x in w if x in "CSTKPF"),0),"number of e":lambda w:w.count("e"),"d":lambda w:int("d" in w),"number of i":lambda w:w.count("i"),"last sign":lambda w:ord(w[-1])}
        def tab(n,P,H):
            W=flat(P); al=np.ones(len(W),bool); pg=np.repeat(np.arange(len(P)),[sum(len(l[0]) for l in L) for _,L in P]); print(n)
            for k,fn in H.items():
                x=np.unique([fn(w) for w in W],return_inverse=True)[1]; h=mi(x,x); g=(mi(x,pg)-np.mean([mi(rng.permutation(x),pg) for _ in range(3)]))/h
                print(f"   {k:<12}"+" ".join(f"{kappa(x,al,l):6.3f}" for l in (1,2,5,20,100,500))+f"   page share {g:.3f}")
        V=voy(); from dig import sel
        fl=lambda P:[(n,[(list(l[0]),l[1],l[2]) for l in L]) for n,L in P]
        from make import join
        for n,P in(("Voynich 1",V["1"]),("Voynich 2+3",V["23"]),("Voynich 2",fl(sel("2"))),("Voynich 3",fl(sel("3"))),("self-copying",pour(V["23"],[join(x) for x in rd("recut/texts/selfcopy_1.txt")]))): tab(n+", 1 2 5 20 100 500 words apart",P,H)
        L=V["23"]; sizes=[sum(len(l[0]) for l in q) for _,q in L]; D={d:(lambda w,d=d:0) for d in ()}
        for c in("c2","c3","a"):
            o=encode(c,"latin",sizes)[0]; P=pour(L,o); tab(f"code {c}, true decimal digits",P,{f"{10**d}s":(lambda x,d=d:x//10**d%10) for d in(4,3,2,1,0)})
    if w=="new":
        V=voy(); L=V["23"]; sizes=[sum(len(l[0]) for l in q) for _,q in L]; m=model()
        T=[]
        for c in("a","b","c4"):
            for note in("roman","voynote"): T.append((f"code {c} {note}",pour(L,render(encode(c,"latin",sizes)[0],note,m))))
        from make import join
        T.append(("self-copying",pour(L,[join(x) for x in rd("recut/texts/selfcopy_1.txt")])))
        T+= [("Voynich 1",V["1"]),("Voynich 2+3",L)]
        for n,P in T: print(n,"new words, slots (persistence, above shuffled blocks, z):"," ".join(f"({a:.2f},{b:+.2f},{z:.1f})" for a,b,z in newwords(P,rng)[:4]),flush=True)
    if w=="shape":
        V=voy(); from make import join
        T={f"Voynich {h}":list(dict.fromkeys(x for x in flat(V[h]) if "?" not in x)) for h in V}; T["Voynich 23 seen 2+"]=[x for x,c in Counter(flat(V["23"])).items() if c>1 and "?" not in x]
        T["self-copying"]=list(dict.fromkeys(join(x) for x in rd("recut/texts/selfcopy_1.txt"))); T["Roman 1-5000"]=[roman(i,"med") for i in range(1,5000)]
        J=[(n,t,(8,10) if c==2 else (5,6,7,8),c) for n,t in T.items() for c in(2,6,15)]
        with Pool(4) as p:
            for r in p.imap(shapej,J): print(f"{r[0]:<20} cost {r[1]:>2} K{r[2]} {r[3]} unseen covered {r[4]:.2f} capacity {r[5]:,.0f} fill {r[6]/r[5]:.5f}",flush=True)
        print("lengths of distinct words, against the best shifted binomial (0 = same, 1 = nothing shared)")
        C=Chain(T["Voynich 23"]); T["letter chain of Voynich"]=list(dict.fromkeys(C.make(rng) for _ in range(6000)))
        for st in("sub","add"): T["Roman 1-999 "+st]=[roman(i,st) for i in range(1,1000)]
        for b in("latin_herbarium_egerton747","castilian_chirino_espejo_menor_dano_medicina"): T[b[:16]]=list(dict.fromkeys(book(b)[:22000]))
        for n,t in T.items():
            c=np.bincount([len(x) for x in t]).astype(float); c/=c.sum(); B=min((.5*np.abs(np.pad(c,(0,40))[:40]-binom.pmf(np.arange(40)-s,k,q)).sum(),k,round(q,2),s) for s in(0,1,2) for k in range(4,21) for q in np.arange(.2,.8,.05)); print(f"{n:<26} mean {np.arange(len(c))@c:.2f} misfit {B[0]:.3f} n={B[1]} p={B[2]} shift {B[3]}")
    if w=="key":
        ref=[b for b in("latin_bacon_secretum_secretorum","latin_michael_scot_liber_introductorius","latin_trotula","latin_aegidius_corboliensis_medicaminum","latin_torrella_imaginibus_astrologicis")]; R=[book(b) for b in ref]; pairs=set(p for r in R for p in zip(r,r[1:]))
        B=book(KEY["latin"][1]); txt="".join("".join(r) for r in R); tri=Counter(txt[i:i+3] for i in range(len(txt)-2)); bi=Counter(txt[i:i+2] for i in range(len(txt)-1)); lp=lambda s:np.mean([np.log2((tri[s[i:i+3]]+.1)/(bi[s[i:i+2]]+2)) for i in range(len(s)-2)])
        for c in("c1","c2","c4","e1"):
            for n in(500,2000,20000):
                o,_=encode(c,"latin",[n],4)
                for bad in(0,.3,.6,.8):
                    x=np.array(o)-1; k=rng.random(n)<bad; x=np.where(k,rng.integers(0,1000 if c=="e1" else len(B),n),x)
                    def sc(s):
                        y=[B[(i+s)%len(B)] for i in x]
                        return lp("".join(a[0] for a in y)) if c=="e1" else np.mean([p in pairs for p in zip(y,y[1:])])
                    S=[sc(int(s)) for s in rng.integers(50,len(B)-50,100 if n<20000 else 40)]; print(f"{c} words {n} misread {bad}: right key {sc(0):.3f} shifted {np.mean(S):.3f} z {(sc(0)-np.mean(S))/np.std(S):.1f}",flush=True)
