"""(a) is our refit of the grille wrong? other refits, 10 texts per match, scored by the ring. Every refit sees the learning sheets only."""
from fair import *; import authors as Au
GMe=RV.GM; T14=GMe.V2_TOLERANCES; KN_=("zipf_s","chain_prob","copy_prob","mutate_prob","exact_rep_prob","suppress_p","novel_rate"); TB=("pw","cw","sw"); LE=("lex_lp","nov_lp"); ED=("line_start_p_prob","line_end_m_prob")
F=json.load(open(R3/"fits.json")); TOP=dict(zipf_s=(.6,2),chain_prob=(0,1),copy_prob=(0,.3),mutate_prob=(.3,1),exact_rep_prob=(0,.05),suppress_p=(0,1),novel_rate=(0,.8))
def learnw(m): pg=RV.read(B/f"give/{m}.learn.txt"); return pg,[[re.sub("[^a-z]","",RV.dec(w)) or "o" for w in l.words] for p in pg for l in p.lines]
def search(m,base,tries=400,seeds=1):
    """the author's distance with the author's own tolerances ("at least 3" stays "at least 3")"""
    pg,L=learnw(m); me=lambda X:GMe.compute_all_metrics([w for l in X for w in l],X); tg=me(L); rng=random.Random(1); T=[]
    for i in range(tries):
        if i==0: s={k:base[k] for k in TOP}
        elif i<tries*2//3: s={k:rng.uniform(*v) for k,v in TOP.items()}
        else: s=dict(sorted(T,key=lambda x:x[0])[i%10][1]); k=rng.choice(list(TOP)); a,z=TOP[k]; s[k]=min(z,max(a,s[k]+rng.gauss(0,.12*(z-a))))
        T.append((np.mean([GMe.score_against_voynich(me([l for p in RV.run_g({**base,**s},pg,1000+i+10000*q) for l in p]),tg,T14)["z_distance"] for q in range(seeds)]),s))
    b=min(T,key=lambda x:x[0]); return {**base,**b[1]},float(b[0]),float(T[0][0])
def ipf(m,P,n=12):
    """tables turned until the MADE words use the parts and lengths as often as the real ones do"""
    pg,L=learnw(m); W=[w for l in L for w in l]; real,_=RV.parts(W); h=lambda x:np.array([sum(min(len(w),9)==k for w in x)+1 for k in range(1,10)],float)/(len(x)+9); hr=h(W); P=json.loads(json.dumps(P))
    for i in range(n):
        X=[RV.dec(w) for s in range(6) for p in RV.run_g(P,pg,7000+10*i+s) for l in p for w in l]; mk,_=RV.parts(X,15); hm=h(X)
        for k,a,b in zip(TB,real,mk): q=np.array(P[k])*(np.array(a)/np.maximum(b,1e-5))**.7; q=np.maximum(q,1e-4); P[k]=list(map(float,q/q.sum()))
        for k in LE: q=np.array(P[k])*(hr/hm)**.7; q=np.maximum(q,1e-4); P[k]=list(map(float,q/q.sum()))
    return P
def job(a):
    v,m=a; pub=RV.published(m[0]); our=F[m+".grille"]["setting"]; t0=time.time(); note=""
    if v=="ours": P=our
    elif v=="published": P=pub
    elif v=="our tables, published rates": P={**pub,**{k:our[k] for k in TB+LE+ED}}
    elif v=="published tables, our rates": P={**our,**{k:pub[k] for k in TB+LE+ED}}
    elif v=="our tables, published lengths and rates": P={**pub,**{k:our[k] for k in TB+ED}}
    elif v=="our tables, author's tolerances": P,a_,b=search(m,{**pub,**{k:our[k] for k in TB+LE+ED}}); note=f"{a_:.2f} {b:.2f}"
    elif v=="published tables, author's tolerances": P,a_,b=search(m,{**pub,**{k:our[k] for k in ED}}); note=f"{a_:.2f} {b:.2f}"
    elif v=="matched tables, author's tolerances": P=ipf(m,{**pub,**{k:our[k] for k in TB+LE+ED}}); P,a_,b=search(m,P); P=ipf(m,P,8); note=f"{a_:.2f} {b:.2f}"
    if v=="unedited program, whole book run":
        n=[len(l.words) for p in RV.read(B/f"give/{m}.layout.txt") for l in p.lines]; X=[]
        for s in range(10): w,_=GEN.gen_chained_markov_grille(seed=5000+s); i=(0 if m[0]=="A" else 10000)+3000; it=iter(w[i:i+sum(n)]); X.append([[[next(it) for _ in l.words] for l in p.lines] for p in RV.read(B/f"give/{m}.layout.txt")])
    else: X=[RV.run_g(P,RV.read(B/f"give/{m}.layout.txt"),5000+s) for s in range(10)]
    X=to_text(X,RV.read(B/f"give/{m}.layout.txt")); J=hv(m)[1]; f=lambda t:[[Au.plain(w) for w in l] for b in t for p in b["pages"] for _,l in p["lines"]]; me=lambda t:GMe.compute_all_metrics([w for l in f(t) for w in l],f(t)); tg=me(J); V=hv(m)[3]
    return v,m,([s34(t,m,k) for k,t in enumerate(X)],det1(X,m)),np.mean([GMe.score_against_voynich(me(t),tg,T14)["passed_count"] for t in X]),np.mean([w in V for t in X for w in T.words_of(t)]),note,{k:P[k] for k in KN_} if v[0]!="u" else {},round(time.time()-t0)
import time,importlib; GEN=importlib.import_module("voynich_bench.generators")
if __name__=="__main__":
    VS=["matched tables, author's tolerances","our tables, author's tolerances","published tables, author's tolerances","ours","published","our tables, published rates","published tables, our rates","our tables, published lengths and rates","unedited program, whole book run"]; R=defaultdict(dict); Q=defaultdict(dict)
    with PPE4() as p:
        for v,m,o,c,k,note,P,s in p.map(job,[(v,m) for v in VS for m in ROUNDS]): R[v][m]=o; Q[v][m]=(c,k,note); print(v,m,"%.1f"%np.mean([x[0] for x in o[0]]),"passes %.1f known words %.0f%%"%(c,100*k),note,{a:round(b,3) for a,b in P.items()},s,"s",flush=True)
    print()
    for v in VS: print(row(v,R[v]),"| author's 14: %.1f | known words %.0f%%"%(np.mean([Q[v][m][0] for m in ROUNDS]),100*np.mean([Q[v][m][1] for m in ROUNDS])))
