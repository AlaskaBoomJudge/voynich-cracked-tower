"""Judge 1: the 34 tests of round one and the four outside lists. judge1.py main | redraw | copy  -> judge1_*.pkl"""
from store import *; import authors as Au,time
R1=json.load(open(B/"results.json",encoding="utf8"))["ruler"]
def cut(t,keep): return [b for i,b in enumerate(t) if i in keep]
def flat_(d): return {(l,k):v for l,x in d.items() for k,v in x.items()}
def full(t,judged_ref,known,r,learn,seed,sh=6):
    o={("Round one",k):v for k,v in measure(t,judged_ref,known,seed,sh).items()}
    o.update(flat_(Au.measures(t,r,learn,seed))); return o
_c={}
def memo(k,f):
    if k not in _c:
        if len(_c)>40: _c.clear()
        _c[k]=f()
    return _c[k]
def job1(a):
    i,r,n,keep=a; L,J=memo(("h",r),lambda:halves(*ROUNDS[r])); X=memo((i,r),lambda:get(i,r)); t=X[n]; J2=J if keep is None or i=="REAL" else cut(J,keep)
    if keep is not None and i!="REAL": t=cut(t,keep)
    if i=="REAL": J2=cut(J,keep)
    rj=memo(("r",r,keep),lambda:ref(J2)); v=memo(("v",r),lambda:set(T.words_of(L))); return a,full(t,rj,v,r,L,9000+n)
# ---------- the ruler for the outside lists: same recipe as round one
def rjob(a): t,r,ref_,s=a; return flat_(Au.measures(t,r,ref_,s))
def ruler_out(pool,r):
    L,J=halves(*ROUNDS[r]); U=(lambda x:x) if ROUNDS[r][0]=="home" else leaves; LL,JJ=U(L),U(J); dr=lambda X,i:X[:i]+X[i+1:]
    if ROUNDS[r][0]!="home": # leaves are left out one at a time, sheets stay sheets
        def wo(S,k): return [b2 for b2 in [dict(key=b["key"],pages=[p for p in b["pages"] if re.match(r"f\d+",p["name"])[0]!=k]) for b in S] if b2["pages"]]
        lv=lambda S:list(dict.fromkeys(re.match(r"f\d+",p["name"])[0] for b in S for p in b["pages"])); A=[wo(J,k) for k in lv(J)]; C=[wo(L,k) for k in lv(L)]
    else: A=[dr(J,i) for i in range(len(J))]; C=[dr(L,i) for i in range(len(L))]
    O=list(pool.map(rjob,[(J,r,L,s) for s in range(5)]+[(L,r,J,s) for s in range(5)]+[(x,r,L,i) for i,x in enumerate(A)]+[(x,r,J,i) for i,x in enumerate(C)])); o={}; na=len(A)
    for k in O[0]:
        z=np.nanmean([x.get(k,np.nan) for x in O[:5]]); l=np.nanmean([x.get(k,np.nan) for x in O[5:10]]); e=math.hypot(se(O[10:10+na],k),se(O[10+na:],k))
        if all(map(math.isfinite,(z,l,e))) and (e>0 or z!=l): o[k]=(float(z),float(max(e,.02*abs(z),1e-6)),float(l))
    return o
def main():
    t0=time.time(); I=RANKED+SIDES+CHEAT
    with ProcessPoolExecutor(3) as pool:
        RU={r:{**{("Round one",k):tuple(v) for k,v in R1[r].items()},**ruler_out(pool,r)} for r in ROUNDS}; print({r:Counter(k[0] for k in RU[r]) for r in RU},round(time.time()-t0),flush=True)
        J=[(i,r,n,None) for i in I for r in ROUNDS for n in range(40 if i in RANKED else 20)]+[("REAL",r,0,None) for r in ROUNDS]; M=defaultdict(list)
        J=[x for x in J if x[0]!="REAL"]
        for q,(a,m) in enumerate(pool.map(job1,J,chunksize=10)):
            M[a[0],a[1]].append(m)
            if q%400==0: print(q,"of",len(J),round(time.time()-t0),"s",flush=True)
    for r in ROUNDS: M["REAL",r]=[{k:v[2] for k,v in RU[r].items()}]
    pickle.dump((RU,dict(M)),open(R2/"judge1_main.pkl","wb"))
def draws(r):
    g=random.Random(5); return [tuple(sorted(g.sample(range(12),8))) for _ in range(6)] if ROUNDS[r][0]=="home" else [(0,1),(0,2),(1,2)]
def redraw():
    """judged sheets redrawn: zero points measured again on the kept sheets, error widths of the full ruler"""
    t0=time.time(); J=[(i,r,n+3*q,k) for r in ROUNDS for q,k in enumerate(draws(r)) for i in RANKED for n in range(3)]; Z=[]
    for r in ROUNDS:
        for k in draws(r): Z.append((r,k))
    with ProcessPoolExecutor(3) as pool:
        M=defaultdict(list)
        for a,m in pool.map(job1,J,chunksize=9): M[a[0],a[1],a[3]].append(m)
        ze={(r,k):(a,b) for (r,k),a,b in zip(Z,pool.map(zjob,[(r,k,0) for r,k in Z]),pool.map(zjob,[(r,k,1) for r,k in Z]))}
    pickle.dump((dict(M),ze),open(R2/"judge1_redraw.pkl","wb")); print("redraw",round(time.time()-t0),"s")
def zjob(a):
    r,k,w=a; L,J=halves(*ROUNDS[r]); J2=cut(J,k); return full(L if w else J2,ref(J2),set(T.words_of(J2 if w else L)),r,J2 if w else L,0,12)
# ---------- copying
def runs_(a,b,near):
    """share of a's words inside runs of 4 or more that follow b in order"""
    pos=defaultdict(list); [pos[w].append(i) for i,w in enumerate(b)]; P=[np.array(sorted(j for v in near(w) for j in pos.get(v,())),int) for w in a]; prev=np.zeros(len(b)+1,np.int32); cov=np.zeros(len(a),bool); best=0
    for i,p in enumerate(P):
        cur=np.zeros_like(prev); cur[p+1]=prev[p]+1; k=int(cur.max()); best=max(best,k)
        if k>=4: cov[i-k+1:i+1]=True
        prev=cur
    return 100*float(cov.mean()),best
def cjob(a):
    i,r,n=a; L,J=halves(*ROUNDS[r]); t=J if i=="JUDGED" else get(i,r)[n]; f=lambda X:[w for l in T.lines_of(X) for w in l]; A,Bw=f(t),f(L); V=set(Bw); pat=defaultdict(set)
    ks=lambda w:[(0,w)]+[(1,w[:j],w[j+1:]) for j in range(len(w))]
    dele=defaultdict(set)
    for v in V:
        for k in ks(v): pat[k].add(v)
        for j in range(len(v)): dele[v[:j]+v[j+1:]].add(v)
    c={}
    def near(w):
        if w not in c:
            s=set().union(*[pat.get(k,()) for k in ks(w)])|dele.get(w,set()); s|={w[:j]+w[j+1:] for j in range(len(w))}&V; c[w]=s
        return c[w]
    x,bx=runs_(A,Bw,lambda w:(w,)); y,by=runs_(A,Bw,near); S_=[]
    for q in range(3): Z=A[:]; random.Random(q).shuffle(Z); S_.append(runs_(Z,Bw,near)[0])
    return i,r,[100*np.mean([w in V for w in A]),x,bx,y,by,float(np.mean(S_))]
def copy():
    J=[(i,r,n) for i in RANKED+SIDES+CHEAT for r in ROUNDS for n in range(8)]+[("JUDGED",r,0) for r in ROUNDS]; C=defaultdict(list)
    with ProcessPoolExecutor(3) as pool:
        for i,r,v in pool.map(cjob,J,chunksize=4): C[i,r].append(v)
    pickle.dump({k:np.mean(v,axis=0) for k,v in C.items()},open(R2/"judge1_copy.pkl","wb")); real={r:C["JUDGED",r][0] for r in ROUNDS}
    print("known words %, exact runs %, longest, runs with one sign of slack %, longest, same after shuffling the text's own words")
    for i in ["JUDGED"]+RANKED+SIDES+CHEAT:
        o=[]
        for r in ROUNDS:
            v=np.mean(C[i,r],axis=0); z=real[r]; y=v[3]>z[3]+2; q=(v[3]-v[5])>(z[3]-z[5])+2; o.append(f"{r} %3.0f %5.1f %4.0f %5.1f %4.0f %4.1f"%tuple(v)+(" OUT" if y and q else " yel" if y else "    "))
        print(f"{i:14s}"+" | ".join(o),flush=True)
if __name__=="__main__": dict(main=main,redraw=redraw,copy=copy)[sys.argv[1]]()
