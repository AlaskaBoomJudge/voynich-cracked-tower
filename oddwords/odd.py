import re, os, sys, random, math, collections, statistics as st
H=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.dirname(H); sys.path.insert(0,os.path.join(ROOT,"lists"))
def sq(w):
    for a,b in (("cth","T"),("ckh","K"),("cph","P"),("cfh","F"),("ch","C"),("sh","S")): w=w.replace(a,b)
    return w
def voynich(p,join=False):
    """scribe -> list of pages (lists of words)"""
    out=collections.defaultdict(lambda:collections.OrderedDict()); d={}; pg=""
    for l in open(os.path.join(ROOT,p),encoding="latin-1"):
        m=re.match(r"<(f\w+)>\s*<!(.*?)>",l)
        if m: pg=m[1]; d=dict(re.findall(r"\$(\w)=(\w)",m[2])); continue
        m=re.match(r"<(f\w+)\.\d+\w*,.P\w>\s+(.*)",l)
        if not m or d.get("H") not in("1","2","3"): continue
        h=d["H"]; lg=d.get("L")
        if (h=="1")!=(lg=="A"): continue
        t=re.sub(r"<->",".",m[2]); t=re.sub(r"<.*?>","",t); t=re.sub(r"\[(.*?):.*?\]",r"\1",t); t=re.sub(r"@\d+;","*",t); t=re.sub(r"[{}']","",t)
        if join: t=t.replace(",","")
        out[h].setdefault(pg,[]).extend(sq(w) for w in re.split(r"[.,\s]+",t) if w and re.fullmatch(r"[a-z]+",w))
    return {h:list(v.values()) for h,v in out.items()}
def cut(pages,n,rng):
    p=pages[:]; rng.shuffle(p); o=[]
    for x in p:
        o+=x
        if len(o)>=n: break
    return o[:n]
class Rule:
    """spelling rule: next sign given up to k signs before, blended over all shorter contexts (Witten-Bell)"""
    def __init__(s,words,k):
        s.k=k; s.c=[collections.defaultdict(collections.Counter) for _ in range(k+1)]; s.n=collections.Counter(words); s.A=set("$")
        for w,n in s.n.items():
            s.A|=set(w)
            for h,a in s.steps(w):
                for j in range(k+1): s.c[j][h[len(h)-j:]][a]+=n
        s.t=[{h:sum(c.values()) for h,c in d.items()} for d in s.c]
    def steps(s,w):
        x="^"*s.k+w+"$"; return [(x[i-s.k:i],x[i]) for i in range(s.k,len(x))]
    def logp(s,w):
        """log chance of w, with w's own occurrences taken out of the counts"""
        n=s.n.get(w,0); S=s.steps(w); own=[collections.Counter() for _ in range(s.k+1)]
        if n:
            for h,a in S:
                for j in range(s.k+1): own[j][h[len(h)-j:],a]+=n
        lp=0; V=len(s.A)+1
        for h,a in S:
            p=1/V
            for j in range(s.k+1):
                g=h[len(h)-j:]; c=s.c[j].get(g)
                if not c: break
                if n:
                    ow={b:m for (q,b),m in own[j].items() if q==g}; T=s.t[j][g]-sum(ow.values()); 
                    if T<=0: break
                    D=sum(1 for b,m in c.items() if m>ow.get(b,0)); m=c.get(a,0)-ow.get(a,0)
                else: T=s.t[j][g]; D=len(c); m=c.get(a,0)
                p=(m+D*p)/(T+D)
            lp+=math.log(p)
        return lp
    def tables(s):
        s.g=[{h:(list(c),list(c.values()),s.t[j][h],len(c)) for h,c in d.items()} for j,d in enumerate(s.c)]; s.L=sorted(s.A)
    def make(s,rng):
        if not hasattr(s,"g"): s.tables()
        while True:
            h="^"*s.k; w=""
            while True:
                j=s.k
                while True:
                    if j<0: a=rng.choice(s.L); break
                    q=s.g[j].get(h[len(h)-j:])
                    if q and rng.random()<q[2]/(q[2]+q[3]): a=rng.choices(q[0],q[1])[0]; break
                    j-=1
                if a=="$": break
                w+=a; h=(h+a)[len(h+a)-s.k:] if s.k else ""
                if len(w)>25: break
            if 0<len(w)<=25: return w
def one(X,Y,k,rng,fakes=6000,bands=12):
    RX,RY=Rule(X,k),Rule(Y,k); real=[w for w,n in RX.n.items() if n<=3]; F=set(); tries=0
    while len(F)<fakes and tries<fakes*12:
        w=RX.make(rng); tries+=1
        if w not in RX.n: F.add(w)
    a=sorted((RY.logp(w),w in RY.n) for w in real); f=sorted((RY.logp(w),w in RY.n) for w in F)
    n=len(a); ed=[a[i*n//bands][0] for i in range(1,bands)]; import bisect
    fb=[[0,0] for _ in range(bands)]
    for s,y in f: b=fb[bisect.bisect_right(ed,s)]; b[0]+=1; b[1]+=y
    ex=[0,0]; ob=[0,0]; N=[0,0]
    for s,y in a:
        i=bisect.bisect_right(ed,s); o=0 if i<bands//2 else 1; b=fb[i]; ex[o]+=(b[1]+.0)/max(1,b[0]); ob[o]+=y; N[o]+=1
    return ob,ex,N
def excess(X,Y,k,rng,**kw):
    """(odd half, likelier half): excess per 100 rare words; found; expected"""
    r=[one(X,Y,k,rng,**kw),one(Y,X,k,rng,**kw)]
    return [(100*sum(q[0][o]-q[1][o] for q in r)/sum(q[2][o] for q in r),sum(q[0][o] for q in r),sum(q[1][o] for q in r)) for o in (0,1)]
