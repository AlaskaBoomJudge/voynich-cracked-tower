"""sidematch.py finished: W10, Timm and Schinner, the self-citation remake, Naibbe; five kinds of test and the detective (paragraph marks hidden from it)
   sidematch.py short: gen_e in his shortened alphabet, B1 and B2; everything shortened alike, ruler made again"""
from store import *; import judge2 as J2, time
from detective import *
RV=ROOT/"data/raw/rivals"
def w10():
    o=[]
    for l in (RV/"w10/w10_final_eva.txt").read_text(encoding="utf8").splitlines():
        m=re.match(r"<\w+\.\d+,.P\d>\s+(.*)",l)
        if m: w=[x for x in re.split(r"[.,\s]+",re.sub(r"<->"," ",m[1]).replace("<%>","").replace("<$>","")) if x]; o.append(w)
    return o
def timm(): return [l.split() for l in (RV/"timm/generated_text.txt").read_text(encoding="utf8").splitlines() if l.strip() and l[0]!="#"]
def rename(L,learn,seed=0):
    """W10's letters -> our signs, one for one: swaps that raise the chance of W10's sign pairs under the learning sheets' pair table"""
    U=[u for u,_ in Counter(u for w in learn for u in w if u[0] not in "{@").most_common(24)]; A=sorted({c for l in L for w in l for c in w}); U=U[:len(A)]; U+=[None]*(len(A)-len(U)); n=len(A); P=np.zeros((n+1,n+1)); q={c:i for i,c in enumerate(A)}
    for l in L:
        for w in l:
            x=[n]+[q[c] for c in w]+[n]
            for a,b in zip(x,x[1:]): P[a,b]+=1
    R=np.full((n+1,n+1),.5); z={u:i for i,u in enumerate(U) if u}
    for w in learn:
        x=[n]+[z.get(u,-1) for u in w]+[n]
        for a,b in zip(x,x[1:]):
            if a>=0 and b>=0: R[a,b]+=1
    G=np.log(R/R.sum(1,keepdims=True)); g=random.Random(seed); best=None
    for t in range(30):
        m=list(range(n)); t and g.shuffle(m); f=lambda m:(P*G[np.ix_(m+[n],m+[n])]).sum(); s=f(m); up=True
        while up:
            up=False
            for i in range(n):
                for j in range(i):
                    m[i],m[j]=m[j],m[i]; v=f(m)
                    if v>s+1e-6: s=v; up=True
                    else: m[i],m[j]=m[j],m[i]
        if best is None or s>best[0]: best=(s,m[:])
    d={c:U[best[1][i]] or "x" for i,c in enumerate(A)}; return [[tuple(d[c] for c in w) for w in l] for l in L],d
def fin(a):
    n,r=a; L,J=halves(*ROUNDS[r]); note=""
    if n in("Self-citation text","Naibbe cipher text"): X=finished(n,J)[:10]
    elif n=="Timm and Schinner": X=chunks([[word(w) for w in l] for l in timm()],J)
    elif n=="W10_FINAL": X=chunks([[word(w) for w in l] for l in w10()],J)
    elif n=="W10, signs renamed by us": y,d=rename(w10(),T.words_of(L)); note=" ".join(f"{k}={v}" for k,v in d.items()); X=chunks(y,J)
    else: X=get(n,r)[:10]
    R={k:tuple(v) for k,v in json.load(open(B/"results.json",encoding="utf8"))["ruler"][r].items()}; rj,v=ref(J),set(T.words_of(L)); ms=[{k:x[2] for k,x in R.items()}] if n=="REAL" else [measure(t,rj,v,9000+i) for i,t in enumerate(X)]
    b=board(R,ms,range(1,6)); o=J2.job((n,r,False,X,False))[2]; W=[w for t in X for w in T.words_of(t)]
    return n,r,len(X),b,float(np.mean([J2.total(x) for x in o["plain"]])),100*np.mean([w in v for w in W]),note
def finished_():
    I=["REAL","W10_FINAL","W10, signs renamed by us","Timm and Schinner","Self-citation text","Naibbe cipher text","drift","skribe","e3","syll","markelov","chain","shuffled"]; D=defaultdict(dict)
    with ProcessPoolExecutor(3) as p:
        for n,r,k,b,a,kn,note in p.map(fin,[(n,r) for n in I for r in ROUNDS]): D[n][r]=dict(n=k,board=b,det=a,known=kn,note=note)
    for n in I: print(f"{n:28s} texts {[D[n][r]['n'] for r in ROUNDS]} five kinds {np.mean([D[n][r]['board']['total'] for r in ROUNDS]):5.1f} | "+" ".join(f"{KN[k]} {np.mean([D[n][r]['board']['kinds'][k] for r in ROUNDS]):.0f}" for k in range(1,6))+f" | detective right {100*np.mean([D[n][r]['det'] for r in ROUNDS]):.1f}% "+str([round(100*D[n][r]['det']) for r in ROUNDS])+f" | known words {np.mean([D[n][r]['known'] for r in ROUNDS]):.0f}%")
    print("sign renaming, A1:",D["W10, signs renamed by us"]["A1"]["note"]); json.dump(D,open(R2/"finished.json","w"),default=float)
# ---------- gen_e
def sh(t):
    import gen_e_side as GS
    return parse(GS.short_text(dump([t])))[0]
SK=lambda:{i:[k for k in v if k!="loop_l"] for i,v in TESTS.items()}  # t against k after l: gone in the short alphabet
def stext(i,r):
    if i.startswith("gen_e"): return parse((R2/f"texts/side_match_short_alphabet/{i}.{r}.txt").read_text(encoding="utf8"))[:20]
    return [sh(t) for t in get(i,r)[:20]]
def shj(a):
    i,r=a; L,J=map(sh,halves(*ROUNDS[r])); rj,v=ref(J),set(T.words_of(L)); X=stext(i,r); m=[] if i=="REAL" else [measure(t,rj,v,9000+k) for k,t in enumerate(X)]
    J2._m[(r,False,True)]=J2.F_(J,False,True); o=J2.job((i,r,False,X,True))[2]; return i,r,m,float(np.mean([J2.total(x) for x in o["plain"]])),o.get("hard") and J2.total(o["hard"])
def short_():
    sys.path.insert(0,str(R2/"adapters/syllable_gen_e")); I=["REAL"]+RANKED+["gen_e_as_published","gen_e_refitted"]; ts=SK(); D=defaultdict(dict)
    with ProcessPoolExecutor(3,initializer=sys.path.insert,initargs=(0,str(R2/"adapters/syllable_gen_e"))) as p:
        R={r:ruler(p,*map(sh,halves(*ROUNDS[r])),"leaf") for r in ("B1","B2")}
        for i,r,m,d,h in p.map(shj,[(i,r) for i in I for r in ("B1","B2")]):
            if i=="REAL": m=[{k:x[2] for k,x in R[r].items()}]
            kd={k:100*float(np.mean([pts(zed(R[r],x,t)) for x in m for t in ts[k]])) for k in ts}; D[i][r]=dict(kinds=kd,total=float(np.mean(list(kd.values()))),det=d,hard=h)
    for i in sorted(I,key=lambda i:-np.mean([D[i][r]["total"] for r in D[i]])): f=lambda k:np.mean([D[i][r][k] for r in D[i]]); print(f"{i:20s} checklist {f('total'):5.1f} | "+" ".join(f"{KN[k]} {np.mean([D[i][r]['kinds'][k] for r in D[i]]):.0f}" for k in range(1,8))+f" | detective right {100*f('det'):.1f}%"+("" if D[i]["B1"]["hard"] is None else f", hard version {100*f('hard'):.1f}%"))
    json.dump(D,open(R2/"short.json","w"),default=float)
if __name__=="__main__": dict(finished=finished_,short=short_)[sys.argv[1]]()
