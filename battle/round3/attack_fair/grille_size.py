"""(a) size, strictness, alphabet: the unedited grille at book length under changed rules; the ring's 34 tests in plain letters"""
from fair import *; import importlib,authors as Au,kit; GEN=importlib.import_module("voynich_bench.generators"); PA=importlib.import_module("voynich_bench.parser"); GMe=RV.GM; T14=GMe.V2_TOLERANCES; me=lambda L:GMe.compute_all_metrics([w for l in L for w in l],L)
def cj(a): L,=a; return me(L)
def let(t): return [dict(key=b["key"],pages=[dict(name=p["name"],lines=[(ps,[tuple(re.sub(r"[^a-z]","","".join(w)) or "o") for w in l]) for ps,l in p["lines"]]) for p in b["pages"]]) for b in t]
def lj(a):
    i,r,n,R,rj,v=a; t=let(store.get(i,r)[n]); m=measure(t,rj,v,9000+n,6); return i,r,100*np.mean([np.mean([pts(zed(R,m,x)) for x in TESTS[k]]) for k in TESTS]),[100*np.mean([pts(zed(R,m,x)) for x in TESTS[k]]) for k in TESTS]
if __name__=="__main__":
    v=PA.parse_voynich_ivtff(ROOT3/"data/raw/zl/ZL3b-n.txt"); L=v["lines"]; lv=lambda f:re.match(r"f\d+|fRos",f)[0]; ks=list(dict.fromkeys(lv(f) for f in v["folio_lines"])); H=[[l for f,x in v["folio_lines"].items() if lv(f) in set(ks[q::2]) for l in x] for q in(0,1)]; rng=random.Random(1); W=[w for l in L for w in l]
    G=[GEN.gen_chained_markov_grille(seed=s)[1] for s in range(20)]; col=PA.collapse_eva_lines; it=iter(rng.sample(W,len(W))); SH=[[next(it) for _ in l] for l in L]; b=[w for f,x in v["folio_lines"].items() for l in x for w in l]
    pgs=[]; 
    for f,x in v["folio_lines"].items(): u=[w for l in x for w in l]; rng.shuffle(u); z=iter(u); pgs+=[[next(z) for _ in l] for l in x]
    ch=lambda X,n:[l for k,l in zip(np.cumsum([len(l) for l in X]),X) if k<=n]
    print("author's tolerances. target whole book"); sc=lambda X,tg:(lambda s:(s["passed_count"],[k for k,t in s["tests"].items() if not t["passed"]]))(GMe.score_against_voynich(me(X),tg,T14))
    with PPE4() as p:
        tg=me(L); ct=me(col(L)); g=list(p.map(cj,[(x,) for x in G])); gc=list(p.map(cj,[(col(x),) for x in G])); ha=list(p.map(cj,[(x,) for x in H]))
        S=lambda ms,t:"%.2f"%np.mean([GMe.score_against_voynich(m,t,T14)["passed_count"] for m in ms])
        print("unedited grille, letters",S(g,tg),"| signs collapsed on both sides with the author's own function",S(gc,ct),"fails",{k:np.mean([not GMe.score_against_voynich(m,ct,T14)["tests"][k]["passed"] for m in gc]) for k in T14})
        print("book words shuffled over the whole book",sc(SH,tg),"| shuffled inside pages",sc(pgs,tg),"| two halves of the book",[sc(x,tg) for x in H])
        d={k:abs(ha[0][k]-ha[1][k]) for k in ha[0]}; print("strictness at book length: |grille - book| / |half 1 - half 2 of the book| per test:",{k:(round(abs(np.mean([x[k] for x in g])-tg[k]),3),round(d[k],3)) for k in T14})
        for n in(2000,5000,10000,20000): print("grille cut to",n,"words against the whole book",S([me(ch(x,n)) for x in G],tg),"| real book, stretches of that length",S([me(ch(L[i:],n)) for i in range(0,3500,350)],tg))
        # ring in plain letters
        print("\nthe ring's 34 tests in plain letters (ch = c+h, aiin = a+i+i+n, own ruler), 10 texts"); Z={}
        for r in ROUNDS:
            a,j,_,_=hv(r); a,j=let(a),let(j); Z[r]=(kit.ruler(p,a,j,"sheet" if ROUNDS[r][0]=="home" else "leaf"),ref(j),set(T.words_of(a)))
        O=defaultdict(list)
        for i,r,s,k in p.map(lj,[(i,r,n,*Z[r]) for i in("kestrel","skribe","line","chain","shuffled","grille","grille_pub") for r in ROUNDS for n in range(10)]): O[i].append((s,k))
        for i,x in O.items(): print(f"{i:12s}{np.mean([a for a,_ in x]):6.1f}",np.round(np.mean([k for _,k in x],axis=0)).astype(int).tolist())
