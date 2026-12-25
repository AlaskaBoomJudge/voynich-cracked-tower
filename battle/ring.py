"""The ring.
  ring.py run [A1 ...]   all contestants on disk, all or some rounds -> results.json, samples in texts/
  ring.py give           writes give/<round>.learn.txt and give/<round>.layout.txt for a new program
  ring.py score F.txt    scores a contestant file; the round is read from its name, e.g. texts/skribe.A1.txt (text format: see README.txt)
"""
from kit import *
import generators as Ge, tournament as TT, echo_wheel as EW, drift_wheel as DW, controls as K
import variants # registers our changed copy of Markelov's scribe as class "V"
NT=40; CORES=3; TESTS={int(k):v for k,v in json.load(open(B/"tests.json",encoding="utf8")).items()}; ALL=sum(TESTS.values(),[])
OLD_LSW=list(vs.Scribe.LINE_START_WEIGHTS)
# ---------- our wheels want plain strings; rare signs travel as single stand-in letters
RARE=sorted({u for g in ("home","stars") for b in sheets(g) for p in b["pages"] for _,l in p["lines"] for w in l for u in w if u[0] in "{@"}); ENC={g:chr(0xE000+i) for i,g in enumerate(RARE)}; DEC={v:k for k,v in ENC.items()}
flat=lambda w:"".join(ENC.get(g,g) for g in w)
unflat=lambda x:T.to_units(tuple(DEC.get(c,c) for c in x))
def rows(bs): return [TT.Row(p["name"],bool(ps),[flat(w) for w in l]) for b in bs for p in b["pages"] for ps,l in p["lines"]]
def back(lines,lay):
    it=iter(lines); return [dict(key=b["key"],pages=[dict(name=p["name"],lines=[(ps,[unflat(w) for w in next(it)]) for ps,l in p["lines"]]) for p in b["pages"]]) for b in lay]
def ours(gen,fit,lay,s): return back(gen(rows(fit),TT.layout(rows(lay)),random.Random(s))[0],lay)
def tune(learn):
    """strengths of the echo and drift wheels from the learning sheets only, by the projects' own yardstick (reuse 1 to 3 lines apart), three texts each"""
    f=rows(learn); sl=TT.layout(f); tg=EW.reuse([r.tokens for r in f]); q=lambda gen:np.mean([EW.reuse(gen(f,sl,random.Random(5+i))[0]) for i in range(3)],axis=0); e=lambda gen:float(abs(q(gen)-tg).sum())
    echo=min(((e(EW.make(a,b,n,0.)),(a,b,n)) for n in (4,12) for a in (.03,.06,.1) for b in (.05,.1,.2)))
    drift=min((e(DW.make(x,0.)),x) for x in (.2,.3,.4,.5,.6,.7,.8,1.)); return echo[1],drift[1]
def settings(r):
    g,q=ROUNDS[r]; s=sheets(g); learn=s[q::2]; lsw,mx=hand(learn)
    if r=="A1": return HIS,None,"published"
    c=[B/f"fits/swap_{g}_{i}.json" for i in (11,12)] if q else [ROOT/f"copying/{x}" for x in ("fit_stars_11.json","fit_stars_12.json","attack/long_stars_21.json")]
    d=[(json.load(open(p,encoding="latin-1")),p) for p in c if p.exists()]; d=min(d,key=lambda x:x[0]["loss"]); return d[0]["params"],(lsw if g=="stars" else None),f"{d[1].name}, loss {d[0]['loss']:.0f}"
REP={k:v for n,o in json.load(open(ROOT/"copying/repairs.json")).items() if n!="pick" for k,v in o.items()}
def make1(name,r,seed):
    g,q=ROUNDS[r]; learn,judged=halves(g,q); rng=random.Random(seed); par,lsw,_=SET[r]["markelov"]; echo,drift=SET[r]["tune"]
    if name.startswith("Markelov"):
        vs.Scribe.LINE_START_WEIGHTS=lsw or OLD_LSW; ex=T.words_of(learn if "all sheets" in name else learn[:1])
        return variants.V(ex,{**par,**REP},rng).write(judged) if "repairs" in name else vs.Scribe(ex,par,rng).write(judged)
    one="one sheet" in name; L=learn[:1] if one else learn
    if name.startswith("Big wheel"): return ours(Ge.wheel_counted_pos,L,judged,seed)
    if name.startswith("Stream"): return ours(Ge.stream_wordpos,L,judged,seed)
    if name.startswith("Echo"): return ours(EW.make(*echo,0.),L,judged,seed)
    if name.startswith("Drift"): return ours(DW.make(drift,0.),L,judged,seed)
    if name.startswith("Letter chain"): return Chain(L).write(judged,rng)
    if name=="Shuffled words":
        w=T.words_of(learn); n=len(T.words_of(judged)); o=[]
        while len(o)<n: x=w[:]; rng.shuffle(x); o+=x
        return T.lay_out(o,judged)
    if name=="CONTROL photocopier": x=learn[:]; rng.shuffle(x); return x
    if name=="CONTROL line thief":
        A=[l for b in learn for p in b["pages"] for ps,l in p["lines"] if ps]; Z=[l for b in learn for p in b["pages"] for ps,l in p["lines"] if not ps]; rng.shuffle(A);rng.shuffle(Z); ia=ib=0; o=[]
        for b in judged:
            P=[]
            for p in b["pages"]:
                X=[]
                for ps,_ in p["lines"]:
                    if ps: X.append((ps,A[ia%len(A)])); ia+=1
                    else: X.append((ps,Z[ib%len(Z)])); ib+=1
                P.append(dict(name=p["name"],lines=X))
            o.append(dict(key=b["key"],pages=P))
        return o
    raise KeyError(name)
C1=["Markelov","Markelov + repairs (our change)","Big wheel","Stream + position","Echo wheel","Drift wheel","Letter chain","Shuffled words"]
SIDE=["Markelov, all sheets as memory (our change)","Big wheel, one sheet","Letter chain, one sheet"]; CT=["CONTROL photocopier","CONTROL line thief"]
# ---------- finished texts
def chunks(lines,judged,maxn=99):
    """lines -> texts as long as the judged pages; own lines kept; sheets and pages are only bins of equal line count (never judged)"""
    n=len(T.words_of(judged)); np_=sum(len(b["pages"]) for b in judged); out=[];cur=[];c=0
    for l in lines:
        if not l: continue
        cur.append((False,l)); c+=len(l)
        if c>=n:
            k=max(1,math.ceil(len(cur)/np_)); pg=[cur[i:i+k] for i in range(0,len(cur),k)]; it=iter(enumerate(pg)); t=[]
            for b in judged:
                P=[dict(name=p["name"],lines=x) for p,(i,x) in zip(b["pages"],it)]
                if P: t.append(dict(key=b["key"],pages=P))
            out.append(t);cur=[];c=0
        if len(out)>=maxn: break
    return out
def finished(name,judged):
    if name=="Self-citation text": return [t for s in (1,3) for t in chunks([[word(w) for w in l] for l in K.self_citation(s)],judged)]
    w=[word(x) for x in K.naibbe_greshko()]; n=len(T.words_of(judged)); return [T.lay_out(w[i:i+n],judged) for i in range(0,len(w)-n+1,n)]
C2=["Self-citation text","Naibbe cipher text"]
# ---------- copying meter
def near1(a,b):
    if a==b: return True
    if abs(len(a)-len(b))>1: return False
    if len(a)==len(b): return sum(x!=y for x,y in zip(a,b))<=1
    if len(a)>len(b): a,b=b,a
    return any(b[:i]+b[i+1:]==a for i in range(len(b)))
def copied(t,learn):
    """-> known words %, % of words in copied runs of 4+, longest run, the same two with one sign of slack"""
    f=lambda X:[w for l in T.lines_of(X) for w in l]; a,b=f(t),f(learn); ia={w:i for i,w in enumerate(dict.fromkeys(a))}; ib={w:i for i,w in enumerate(dict.fromkeys(b))}; A=np.array([ia[w] for w in a]); Bv=np.array([ib[w] for w in b]); o=[100*np.mean([w in ib for w in a])]
    E=np.zeros((len(ia),len(ib)),bool)
    for w,i in ia.items():
        if w in ib: E[i,ib[w]]=True
    N=np.array([[near1(x,y) for y in ib] for x in ia])
    for M in (E,N):
        prev=np.zeros(len(Bv)+1,np.int32); cov=np.zeros(len(A),bool); best=0
        for i,x in enumerate(A):
            cur=np.zeros_like(prev); m=M[x][Bv]; cur[1:][m]=prev[:-1][m]+1; k=int(cur.max()); best=max(best,k)
            if k>=4: cov[i-k+1:i+1]=True
            prev=cur
        o+=[100*cov.mean(),best]
    return [float(x) for x in o]
# ---------- running
SET={}; REFS={}
def init(S,R): SET.update(S); REFS.update(R)
def job(a):
    name,r,seed,arg=a; t=arg if arg is not None else make1(name,r,seed); raw=t; t=normal(t)
    ok=[["".join(w) for w in l] for l in T.lines_of(t)]==[["".join(w) for w in l] for l in T.lines_of(raw)] # nothing lost on the way through the text file
    rj,v=REFS[r]; m=measure(t,rj,v,seed); g,q=ROUNDS[r]
    return name,r,seed,m,(copied(t,halves(g,q)[0]) if seed%100<4 else None),ok,(dump([t],f"{name}, round {r}, first of its texts") if seed%100==0 else None)
def board(R,ms,kinds=range(1,8)):
    """per test: mean points and mean z; per kind; total"""
    Zs={k:[zed(R,m,k) for m in ms] for k in ALL}; P={k:float(np.mean([pts(z) for z in Zs[k]])) for k in ALL}; q={k:float(np.nanmean(Zs[k])) if not all(map(math.isnan,Zs[k])) else float("nan") for k in ALL}
    pas={k:float(np.mean([abs(z)<2 for z in Zs[k]])) for k in ALL}; kd={i:100*float(np.mean([P[k] for k in TESTS[i]])) for i in kinds}
    return dict(points=P,z=q,passed=pas,kinds=kd,total=float(np.mean(list(kd.values()))),n=len(ms),npass=sum(pas[k] for i in kinds for k in TESTS[i]))
def prepare(pool,rs):
    S={};R={};F={}
    for r in rs:
        g,q=ROUNDS[r]; learn,judged=halves(g,q); S[r]=dict(markelov=settings(r),tune=tune(learn)); R[r]=ruler(pool,learn,judged,"sheet" if g=="home" else "leaf"); F[r]=(ref(judged),set(T.words_of(learn)))
        print(r,"learn",len(T.words_of(learn)),"judged",len(T.words_of(judged)),"| Markelov:",S[r]["markelov"][2],"| echo, drift:",S[r]["tune"],flush=True)
    return S,R,F
def run(rs):
    with ProcessPoolExecutor(CORES) as pool: S,R,F=prepare(pool,rs)
    J=[]
    for r in rs:
        judged=halves(*ROUNDS[r])[1]
        for n in C1+SIDE+CT: J+=[(n,r,9000+i,None) for i in range(NT)]
        for n in C2: J+=[(n,r,9000+i,t) for i,t in enumerate(finished(n,judged)[:NT])]
    M=defaultdict(list);Cp=defaultdict(list);bad=Counter()
    with ProcessPoolExecutor(CORES,initializer=init,initargs=(S,F)) as pool:
        for i,(n,r,s,m,c,ok,tx) in enumerate(pool.map(job,J,chunksize=4)):
            M[n,r].append(m); bad[n]+=not ok
            if c: Cp[n,r].append(c)
            if tx: (B/"texts"/(re.sub(r"[^a-z0-9]+","_",n.lower()).strip("_")+f".{r}.txt")).write_text(tx,encoding="utf8")
            if i%200==0: print(i,"of",len(J),flush=True)
    out=dict(rounds={},ruler=R,settings=S,not_same_after_file=dict(bad))
    for r in rs:
        learn,judged=halves(*ROUNDS[r]); q={n:board(R[r],M[n,r],range(1,6) if n in C2 else range(1,8)) for n in C1+SIDE+CT+C2}
        q["REAL other half"]=board(R[r],[{k:v[2] for k,v in R[r].items()}])
        for n in q: q[n]["copied"]=[float(x) for x in np.mean(Cp[n,r],axis=0)] if (n,r) in Cp else copied(learn,learn)
        q["REAL judged pages"]=dict(copied=copied(judged,learn)); out["rounds"][r]=q
    f=B/"results.json"
    if f.exists():
        old=json.load(open(f,encoding="utf8"))
        for k in ("rounds","ruler","settings"): out[k]={**old[k],**out[k]}
        out["not_same_after_file"]=dict(Counter(old["not_same_after_file"])+bad)
    json.dump(out,open(f,"w",encoding="utf8"),indent=1,ensure_ascii=False)
if __name__=="__main__":
    c=sys.argv[1] if len(sys.argv)>1 else ""
    if c=="run": run(sys.argv[2:] or list(ROUNDS))
    elif c=="give":
        (B/"give").mkdir(exist_ok=True)
        for r,(g,q) in ROUNDS.items():
            learn,judged=halves(g,q); (B/f"give/{r}.learn.txt").write_text(dump([learn],f"learning sheets, round {r}"),encoding="utf8")
            (B/f"give/{r}.layout.txt").write_text(dump([[dict(key=b["key"],pages=[dict(name=p["name"],lines=[(ps,[("x",)]*len(l)) for ps,l in p["lines"]]) for p in b["pages"]]) for b in judged]],f"layout to fill, round {r}: every x is one word"),encoding="utf8")
    elif c=="score":
        p=Path(sys.argv[2]); r=next(x for x in ROUNDS if f".{x}." in p.name); D=json.load(open(B/"results.json",encoding="utf8")); learn,judged=halves(*ROUNDS[r]); R=D["ruler"][r]; tx=parse(p.read_text(encoding="utf8")); marked="@sheet" in p.read_text(encoding="utf8")
        if not marked: tx=[y for x in tx for y in chunks([l for l in T.lines_of(x)],judged)] or sys.exit("text is shorter than the judged pages")
        rj,v=ref(judged),set(T.words_of(learn)); b=board(R,[measure(t,rj,v,9000+i) for i,t in enumerate(tx)],range(1,8) if marked else range(1,6)); o=copied(tx[0],learn); real=D["rounds"][r]["REAL judged pages"]["copied"]
        print(p.name,"texts",len(tx),"| total %.1f"%b["total"],"(seven kinds)" if marked else "(five kinds, class 2)","| passes %.1f"%b["npass"]); [print("  ",KN[i],"%.0f"%x) for i,x in b["kinds"].items()]
        print("   known words %.0f%%, in copied runs %.1f%% (real pages %.1f%%), longest run %d%s"%(o[0],o[1],real[1],o[2],"  OUT: REPRINTS REAL TEXT" if o[1]>real[1]+2 else ""))
    else: print(__doc__)
