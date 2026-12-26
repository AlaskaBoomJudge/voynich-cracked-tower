"""Attack on the p = t alphabet. Own code; only the transcription reader comes from undo/attack/lib.py.
A page = first-line words and lower-line words, line-first and line-last words kept apart. p and f are both written 9, cph and cfh 8.
A STORY says which plain string z a fancy string stood for: 9C (p+ch) from z, 9S (p+sh) from z, 9 (before anything else) from z.
  look score      = (1) enough plain words of that kind must exist to supply the p words, or it pays; (2) how well exact word frequencies of lower lines (same page, backed by same scribe and style) predict WHICH p words occur,
                    given the setting (what stands before and after p). Properly normalized, so an easy target earns nothing.
  shortfall score = rates are learned from p words only; then: are the plain words that each story uses up really the ones missing on first lines?
                    0 = all plain words thinned alike."""
import sys,json,re,zlib,numpy as np
from collections import Counter,defaultdict
sys.path.insert(0,"undo/attack")
import lib as U
FOLD=str.maketrans("pfPF","9988"); SHOW={"C":"ch","S":"sh","T":"cth","K":"ckh","9":"p","8":"cph"}
sh=lambda w:"".join(SHOW.get(c,c) for c in w)
def pages(src):
    P={}
    for l in U.load(src):
        w=[x.translate(FOLD) for x in l["w"]]; g=P.setdefault(l["p"],dict(id=l["p"],s=str(l["s"]),H=l["H"],Lg=l["L"],st=f'{l["H"]}{l["L"]}',T=[],L=[],T0=[],F0=[],lines=[]))
        good=lambda x:"?" not in x
        g["lines"].append((l["top"],w)); (g["T"] if l["top"] else g["L"]).extend(x for x in w[1:-1] if good(x)); (g["T0"] if l["top"] else g["F0"]).extend(x for x in w[:1] if good(x))
    return [g for g in P.values() if len(g["L"])>=15 and g["T"]]
def latin():
    j=json.load(open("tinyai/latin.json",encoding="utf8")); V=[]
    for k,(n,L) in enumerate(j["PG"]):
        g=dict(id=n,s=str(k//4),H="L",Lg="L",st="L",T=[],L=[],T0=[],F0=[],lines=[])
        for w,t,e in L: g["lines"].append((t,w)); (g["T"] if t else g["L"]).extend(w[1:-1]); (g["T0"] if t else g["F0"]).extend(w[:1])
        if len(g["L"])>=15 and g["T"]: V.append(g)
    return V
class Tri:
    def __init__(s,W):
        s.t=defaultdict(Counter); s.d=defaultdict(Counter); s.u=Counter()
        for w in W:
            q="^^"+w+"$"
            for i in range(2,len(q)): s.t[q[i-2:i]][q[i]]+=1; s.d[q[i-1]][q[i]]+=1; s.u[q[i]]+=1
        s.N=sum(s.u.values()); s.K=sorted(s.u); s.m={}; s.pr={}
    def ch(s,a,b):
        u=(s.u[b]+.1)/(s.N+4); D=s.d[a[1]]; d=(D[b]+2*u)/(sum(D.values())+2); T=s.t[a]; return (T[b]+2*d)/(sum(T.values())+2)
    def __call__(s,w):
        if w not in s.m:
            q="^^"+w+"$"; r=1.
            for i in range(2,len(q)): r*=s.ch(q[i-2:i],q[i])
            s.m[w]=r
        return s.m[w]
    def sample(s,n,rg):
        o=[]
        for _ in range(n):
            a="^^"; w=""
            while len(w)<14:
                if a not in s.pr: p=np.array([s.ch(a,c) for c in s.K]); s.pr[a]=np.cumsum(p/p.sum())
                c=s.K[min(int(np.searchsorted(s.pr[a],rg.random())),len(s.K)-1)]
                if c=="$": break
                w+=c; a=a[1]+c
            if w: o.append(w)
        return o
def left(w,i): return "^" if i==0 else "^o" if w[:i]=="o" else "qo" if w[:i].endswith("qo") else "o" if w[i-1]=="o" else "x"
COMP="CS"          # the signs that count as a changed neighbor (Latin practice sets its own)
def nxt(w,i): return "$" if i>=len(w) else w[i] if w[i] in "oa" else "x"
class World:
    LAM=.8; M=60
    def __init__(s,P,seed=1,comp="CS",ns=30000):
        s.P=P; s.comp=comp; rg=np.random.default_rng(seed); s.sheets=sorted({g["s"] for g in P}); s.six={x:i for i,x in enumerate(s.sheets)}
        np_=lambda W:[w for w in W if not set(w)&set("98")]
        s.L=[np_(g["L"]) for g in P]; s.T=[np_(g["T"]) for g in P]; s.p=[[w for w in g["T"] if w.count("9")==1 and "8" not in w] for g in P]; s.n8=[sum("8" in w for w in g["T"]) for g in P]
        st=sorted({g["st"] for g in P}); s.st=[st.index(g["st"]) for g in P]; s.tri=[]; s.cs=[]; smp=[]
        for k in range(len(st)):
            W=[w for i,l in enumerate(s.L) if s.st[i]==k for w in l]; s.tri.append(Tri(W)); s.cs.append(Counter(W)); smp.append(s.tri[-1].sample(ns,rg))
        V=sorted({w for l in s.L for w in l}|{w for l in s.T for w in l}|{w for l in smp for w in l}); s.V=V; ix={w:i for i,w in enumerate(V)}; s.ix=ix
        s.smp=[(np.array([ix[w] for w in l])) for l in smp]; s.Lx=[np.array([ix[w] for w in l]) for l in s.L]; s.Tx=[np.array([ix[w] for w in l],int) for l in s.T]
        # page distribution over V (counts part + sampled spelling part)
        B=np.zeros((len(st),len(V)))
        for k in range(len(st)):
            c=np.zeros(len(V)); [np.add.at(c,s.Lx[i],1) for i in range(len(P)) if s.st[i]==k]; B[k]=s.LAM*c/c.sum()+(1-s.LAM)*np.bincount(s.smp[k],minlength=len(V))/len(s.smp[k])
        s.B=B; s.nL=np.array([len(x) for x in s.Lx]); s.nT=np.array([len(g["T"]) for g in P]); s.cpg=[Counter(l) for l in s.L]; s.nst=[sum(c.values()) for c in s.cs]
        s.E=np.zeros((len(P),len(V)),np.float32)
        for i in range(len(P)): e=s.M*B[s.st[i]].copy(); np.add.at(e,s.Lx[i],1); s.E[i]=e/(s.nL[i]+s.M)
        s.psheet=np.array([s.six[g["s"]] for g in P]); s.cache={}
    def pr(s,i,w):   # page probability of an exact plain word
        k=s.st[i]; return (s.cpg[i][w]+s.M*(s.LAM*s.cs[k][w]/s.nst[k]+(1-s.LAM)*s.tri[k](w)))/(s.nL[i]+s.M)
    def parse(s,u,part):
        i=u.index("9"); n=u[i+1] if i+1<len(u) else "$"
        if part=="B": return (i,(left(u,i),n),u[i+2:]) if n in s.comp else None
        return None if n in s.comp else (i,(left(u,i),nxt(u,i+1)),u[i+1:])
    def zz(s,z,n): return z.replace("<","").replace("~",n) # ~ = the companion sign itself
    def sites(s,z,part):
        """matrix word x setting: places in each plain word where the story could apply"""
        if (z,part) in s.cache: return s.cache[z,part]
        LFT=("^","^o","qo","o","x"); R_=s.comp if part=="B" else ("o","a","$","x"); C=[(a,b) for a in LFT for b in R_]; ci={c:i for i,c in enumerate(C)}; r=[];c=[]
        for n in (s.comp if part=="B" else "-"):
            q=s.zz(z,n)
            for wi,w in enumerate(s.V):
                if z[:1]=="<":   # story: the whole front (p, op, qop) was added to a plain word
                    if w.startswith(q) and not(part=="A" and w[:1] in s.comp):
                        for a in("^","^o","qo"): r.append(wi); c.append(ci[(a,n if part=="B" else nxt(w,len(q)))])
                for i in range(len(w)-len(q)+1):
                    if z[:1]=="<" and left(w,i) in("^","^o","qo"): continue
                    if w.startswith(q,i):
                        if part=="A" and i+len(q)<len(w) and w[i+len(q)] in s.comp: continue
                        r.append(wi); c.append(ci[(left(w,i),n if part=="B" else nxt(w,i+len(q)))])
        from scipy.sparse import csr_matrix
        s.cache[z,part]=(csr_matrix((np.ones(len(r),np.float32),(r,c)),shape=(len(s.V),len(C))),C,ci); return s.cache[z,part]
    def look(s,z,part,strict=False):
        """per page: number of p words, sum of log2 chance"""
        M_,C,ci=s.sites(z,part); D=(M_.T@s.E.T).T; n_,sup_,_c=s.rates(z,part,np.ones(len(s.P))); sup_=np.maximum(sup_,1e-4*s.nT.sum()); room=np.log2(np.minimum(1,.95*sup_/np.maximum(n_,1))); o=np.zeros((len(s.P),2)); s.last=[]
        for g,W in enumerate(s.p):
            for u in W:
                q=s.parse(u,part)
                if q is None: continue
                i,ctx,rest=q; src=("" if z[:1]=="<" and ctx[0] in("^","^o","qo") else u[:i])+(s.zz(z,ctx[1]) if part=="B" else z.replace("<",""))+rest
                if not src: src="?"
                k=ci[ctx]; den=D[g,k] if not strict else sum(D[g,ci[c]] for c in C if part=="A" or c[1]==ctx[1])
                v=np.log2(min(s.pr(g,src)/max(den,1e-4),1.))+(0 if strict else room[k]); o[g]+=(1,v); s.last.append((g,u,src,v))
        return o
    def rates(s,z,part,use):
        """rate per setting from p words only: p words / first-line places the story offers"""
        M_,C,ci=s.sites(z,part); n=np.zeros(len(C))
        for g in np.flatnonzero(use):
            for u in s.p[g]:
                q=s.parse(u,part)
                if q: n[ci[q[1]]]+=1
        sup=np.asarray((s.nT*use)@(M_.T@s.E.T).T); return n,sup,C
    def short(s,Z,use,judge):
        """Z = list of (z,part,weight). returns per page (words, bits over even thinning) on judge pages"""
        m=np.ones(len(s.V))
        for z,part,wt in Z:
            n,sup,C=s.rates(z,part,use); m-=wt*(s.sites(z,part)[0]@(n/np.maximum(sup,1e-9)).clip(0,.95))
        m=m.clip(.05,None); o=np.zeros((len(s.P),2)); bar=s.E@m/s.E.sum(1)
        for g in np.flatnonzero(judge): o[g]=(len(s.Tx[g]),np.log2(m[s.Tx[g]]/bar[g]).sum())
        return o
    def boot(s,x,n=400,seed=3):
        """x: per page array; bootstrap sums by sheet -> (n, cols)"""
        S=np.zeros((len(s.sheets),x.shape[1])); np.add.at(S,s.psheet,x); rg=np.random.default_rng(seed); return rg.multinomial(len(S),np.ones(len(S))/len(S),size=n)@S
    def classes(s,F):
        """expected and seen number of first-line words of each class; F: name -> test. Same pages."""
        r={}
        for n,f in F.items():
            v=np.array([bool(f(w)) for w in s.V],float); e=s.nT*(s.E@v); o=np.array([v[t].sum() for t in s.Tx]); r[n]=np.c_[e,o]
        return r
# ---- planting
def plant(P,case,rg,share=None,letter="t",neigh=("e","r"),addbefore=None,rate=.5,rate2=.5):
    """case: letter = plain dressed letter; pair = the letter is dressed and a following neigh[0] becomes neigh[1]; mark = an added sign"""
    o=[]
    for g in P:
        T=[]
        for w in g["T"]:
            k=[i for i,c in enumerate(w) if c==letter]
            if case in("letter","pair") and k and rg.random()<rate:
                i=k[rg.integers(len(k))]
                if case=="pair" and i+1<len(w) and w[i+1]==neigh[0]: w=w[:i]+"9"+neigh[1]+w[i+2:]
                else: w=w[:i]+"9"+w[i+1:]
            elif case=="mark" and rg.random()<rate2: w="9"+w
            T.append(w)
        o.append(dict(g,T=T))
    return o
