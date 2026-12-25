import sys,os,io,contextlib
W=os.path.dirname(os.path.abspath(__file__)); G="PROJECT/guides"
for v in("OPENBLAS_NUM_THREADS","OMP_NUM_THREADS","MKL_NUM_THREADS"): os.environ[v]="1"
sys.path.insert(0,G); os.chdir(G); sys.argv=["x"]
with contextlib.redirect_stdout(io.StringIO()):
    from scribal import *
    import medvoy
import unicodedata as U, subprocess
HID=medvoy.HID
Z4=zipfile.ZipFile(SC+"vienna4135/cod4135.zip"); P4=[n for n in sorted(Z4.namelist()) if n.endswith(".xml") and "/page/" in n and "sample" not in n]
RAW={n:page(Z4.read(n)) for n in P4}; pg={n:join(RAW[n]) for n in P4}
UID={n:re.search(r'userId="(\d+)"',Z4.read(n).decode("utf8"))[1] for n in P4}; NR={n:int(re.search(r'pageNr="(\d+)"',Z4.read(n).decode("utf8"))[1]) for n in P4}
def cat(ns): return [((n,a),w) for n in ns for a,w in pg[n]]
bare=lambda s:[(a,y) for a,w in s if (y:="".join(c for c in U.normalize("NFD",w) if not U.combining(c)))]
def latin(h,n=21700): return [(i//8,w) for i,w in enumerate([w for _,x in medvoy.book(h) for w in x])][:n]
def seam(s,seed,src=None,l=0.,rnd=False):
    """project recipe; src = other text to take counts and words from; l = smoothing toward plain start frequencies; rnd = learn from word-shuffled source"""
    r=random.Random(seed); q=collections.defaultdict(collections.Counter); by=collections.defaultdict(list); S0=src or s; w=[x for _,x in S0]; p=[a for a,_ in S0]
    if rnd:
        for i in range(0,len(w),500): x=w[i:i+500]; r.shuffle(x); w[i:i+500]=x
    F=[w[i] for i in range(len(w)) if i==0 or p[i]!=p[i-1]]; al=collections.Counter()
    for i,x in enumerate(w):
        by[x[:2]].append(x)
        if i and p[i]==p[i-1]: q[w[i-1][-2:]][x[:2]]+=1; al[x[:2]]+=1
    ks,vs=list(al),list(al.values()); pp=[a for a,_ in s]; o=[]
    for i in range(len(pp)):
        if not(i and pp[i]==pp[i-1]): o.append(r.choice(F)); continue
        c=q.get(o[-1][-2:]); n=sum(c.values()) if c else 0
        if n==0 or (l and r.random()<l/(n+l)): k=r.choices(ks,vs)[0]
        else: k=r.choices(list(c),list(c.values()))[0]
        o.append(r.choice(by[k]))
    return list(zip(pp,o))
def lines_(s):
    L=[]; c=object()
    for a,w in s:
        if a!=c: L.append([]); c=a
        L[-1].append(w)
    return L
def cov(s): c=collections.Counter(w for _,w in s); return 100*sum(v for _,v in c.most_common(100))/len(s),len(c)
def tm(s,offs=(0,125,250,375)):
    """tie at several block offsets: mean, low, high"""
    v=[tie(s[o:]) for o in offs]; return np.mean(v),min(v),max(v)
N=21700
