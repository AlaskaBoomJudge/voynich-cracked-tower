"""Special words and names: books cut into entries, fakes, measures."""
import re,os,numpy as np,difflib
from collections import Counter,defaultdict
from scipy.stats import binom
Rt=os.path.join(os.path.dirname(os.path.abspath(__file__)),"..",".."); M=Rt+"/data/raw/medieval_books/"
rd=lambda f: open(M+f,encoding="utf8",errors="replace").read()
STOP=set("de et del della delle degli dell deir dei la las los el vna yerua que es dicha virtud virtudes alio modo sive cioe lo le li bangno bagno bangnio bagnio sudatorio dicto po figura signo estrellas sus dela delas son en maiore minore alia arbore cap ove ovvero ue ms san sancta santa s capitulo contra per pro ad cum in para commo otra otro primera".split())
def words(t):
    t=re.sub(r"(\w)[-¬]\s*\n\s*(\w)",r"\1\2",t).lower(); t=re.sub(r"\[[^\]]*\]|<[^>]*>|[‹›]"," ",t)
    return [w for w in re.findall(r"[^\W\d_]+",t) if len(w)<25]
def split(t,rx):
    m=list(re.finditer(rx,t)); return [(a.group(1),t[a.end():(b.start() if b else len(t))]) for a,b in zip(m,m[1:]+[None])]
def names(h): return [w for w in words(h) if w not in STOP and len(w)>2 and not re.fullmatch(r"[xvijlc]+o?",w)]
def book(n):
    """list of (name words, entry words); headings are taken out"""
    if n=="egerton": E=split(rd("latin_herbarium_egerton747.txt"),r"(?m)^(DE [A-Z ]+)$")
    elif n=="macerlat": E=split(rd("latin_macer_floridus.txt"),r"(?m)^[IVXLC]+\. ([A-ZËÆ ]+)\.")
    elif n=="macercas":
        t=rd("castilian_macer_herbolario_ms.txt"); t=t[t.index("adelante Et comjença"):]
        E=split(t,r"(?i)(capitulo[\s\S]{0,25}?v[ij]rtudes\s*/?\s*(?:de|del|dela|della)?\s*(?:l|la|las|los)?\s+[^\n]*|capitulo[\s\S]{0,25}?v[ie]rtud\w*\s*/?\s*(?:de|del)?\s*(?:l|la|las|los)?\s+[^\n]*)\n")
    elif n=="crescenzi": E=split(rd("italianmed_crescenzi_libro_sesto_orti_erbe_volgarizzamento.txt"),r"(?m)^[CG]AP\.? [^\n]*\n\s*\n([^\n]*)\n")[2:]
    elif n=="pozzuoli": E=split(rd("italianmed_bagni_di_pozzuoli_trattato_napoletano_sec15.txt"),r"(?m)^((?:LO|LA|Lo) (?:BA|SUD|BOL|SOL|Ba)[^\n]*)\n")
    elif n=="viterbo":  E=[(re.sub(r"^.*?balneum","",a),b) for a,b in split(rd("latin_viterbo_de_balneis.txt"),r"((?:Balneum|balneum) \w+ (?:et ultimum )?est balneum(?: de)?(?: Aqua)? \w+)")]
    elif n=="stars":
        t=rd("castilian_libros_saber_astronomia.txt"); t=t[:t.index("estrellas de dientro -")]
        E=split(t,r"(?m)^(Dela figura [^\n]*)\n")
    elif n in("trotula","platearius","scot","torrella","tratados"):
        f=dict(trotula="latin_trotula.txt",platearius="latin_platearius_practica.txt",scot="latin_michael_scot_liber_introductorius.txt",torrella="latin_torrella_imaginibus_astrologicis.txt",tratados="castilian_medicina_tratados_menores.txt")[n]
        t=rd(f); E=[("",x) for x in (re.split(r"¶",t) if n=="tratados" else re.split(r"\n\s*\n",t))]
    return [(names(a),words(b)) for a,b in E]
def isname(w,N,fuzzy=False):
    w=w.replace("y","i").replace("j","i").replace("ch","c")
    for n in N:
        n=n.replace("y","i").replace("j","i").replace("ch","c"); k=max(4,len(n)-2)
        if w==n or len(n)>=4 and len(w)>=4 and w[:k]==n[:k]: return True
        if fuzzy and len(w)>=4 and difflib.SequenceMatcher(None,w,n).ratio()>=.78: return True
    return False
def shape(B,lens,rng):
    """entries cut to the page lengths. returns units, names"""
    B=[b for b in B if len(b[1])>=20]; ix=list(rng.permutation(len(B))); lens=sorted(lens,reverse=True); left=sorted(ix,key=lambda i:-len(B[i][1])); out=[]
    fit=[]
    for l in lens: # longest pages choose at random among entries long enough
        ok=[i for i in left if len(B[i][1])>=l]
        if not ok: continue
        i=ok[rng.integers(len(ok))]; left.remove(i); fit.append((i,l))
    fit.sort()
    return [B[i][1][:l] for i,l in fit],[B[i][0] for i,_ in fit]
# ---------- Voynich
join=lambda w: w.replace("cth","T").replace("ckh","K").replace("cph","P").replace("cfh","F").replace("ch","C").replace("sh","S")
def voynich(h,l,kind,unit="page",src="ZL"):
    raw=open(Rt+"/data/raw/zl/ZL3b-n.txt",encoding="utf8",errors="replace").read()
    meta={m[1]:dict(re.findall(r"\$(\w)=(\w)",m[2])) for m in re.finditer(r"(?m)^<(f[^.>,\s]+)>\s*<!([^>]*)>",raw)}
    U=[];id=[];cur=None;new=True
    for x in raw.split("\n"):
        m=re.match(r"<(f[^.>,\s]+)>",x)
        if m: cur=m[1]; new=True; continue
        m=re.match(r"<f[^>]*?,[@+*=&~/!]*(P\w*)[^>]*>\s*(.*)",x); g=meta.get(cur,{})
        if not m or (g.get("H"),g.get("L"),g.get("I"))!=(h,l,kind): continue
        t=m[2]; top="<%>" in t; t=re.sub(r"<->",".",t); t=re.sub(r"<[^>]*>","",t); t=re.sub(r"\[([^:\]]*):[^\]]*\]",r"\1",t); t=re.sub(r"@\d+;","?",t); t=re.sub(r"[{}']","",t)
        q=[join(w) for w in re.split(r"[.,\s]+",t) if w and "?" not in w]
        if new or (unit=="par" and top): U.append([]); id.append(cur); new=False
        U[-1]+=q
    k=[i for i,u in enumerate(U) if len(u)>=(30 if unit=="page" else 12)]
    return [U[i] for i in k],[id[i] for i in k]
SEC={"plants, scribe 1 A":("1","A","H","page"),"bathing, scribe 2 B, pages":("2","B","B","page"),"bathing, scribe 2 B, paragraphs":("2","B","B","par"),"plants, scribe 2 B":("2","B","H","page"),"stars, scribe 3 B, paragraphs":("3","B","S","par"),"stars, scribe 3 B, pages":("3","B","S","page")}
# ---------- fakes
AB=lambda U: sorted({c for u in U for w in u for c in w})
def edit(w,A,rng):
    k=rng.integers(3); i=rng.integers(len(w)); c=A[rng.integers(len(A))]
    return w[:i]+c+w[i+1:] if k==0 else (w[:i]+w[i+1:] if len(w)>2 else w+c) if k==1 else w[:i]+c+w[i:]
def cut(s,U):
    o=[];i=0
    for u in U: o.append(list(s[i:i+len(u)])); i+=len(u)
    return o
def deal(U,rng): s=[w for u in U for w in u]; return cut([s[i] for i in rng.permutation(len(s))],U)
def shift(U,rng): s=[w for u in U for w in u]; k=int(rng.integers(1,len(s))); return cut(s[k:]+s[:k],U)
def copier(U,rng,c,near=0,ch=.3):
    """dealt words, each replaced with chance c by an earlier word (from this page, or from the last `near` words), changed by one sign with chance ch"""
    D=deal(U,rng); A=[x for u in U for w in u for x in w]; past=[]
    for u in D:
        for i in range(len(u)):
            P=past[-near:] if near else u[:i]
            if P and rng.random()<c:
                w=P[rng.integers(len(P))]; u[i]=edit(w,A,rng) if rng.random()<ch else w
            past.append(u[i])
    return D
def chain(U,rng):
    G=defaultdict(list)
    for u in U:
        for w in u:
            s="^^"+w+"$"
            for i in range(2,len(s)): G[s[i-2:i]].append(s[i])
    def g():
        s="^^"
        while len(s)<22:
            c=G[s[-2:]][rng.integers(len(G[s[-2:]]))]
            if c=="$": break
            s+=c
        return s[2:] or "a"
    return [[g() for _ in u] for u in U]
def loose(U,rng,q):
    A=[x for u in U for w in u for x in w]; V={}
    def f(w):
        if w not in V: V[w]=[edit(w,A,rng) for _ in range(2)]
        return V[w][rng.integers(2)] if rng.random()<q else w
    return [[f(w) for w in u] for u in U]
class Flavour:
    """each page has its own taste in signs (all signs, first signs, last signs); fitted with shrinkage, strength chosen on held-out halves"""
    def __init__(s,U):
        s.U=U; c=Counter(w for u in U for w in u); s.V=list(c); ix={w:i for i,w in enumerate(s.V)}; F={}
        rows=[Counter([("a",x) for x in w]+[("f",w[0]),("l",w[-1]),("n",min(len(w),9))]) for w in s.V]
        for r in rows:
            for k in r: F.setdefault(k,len(F))
        X=np.zeros((len(s.V),len(F)))
        for i,r in enumerate(rows):
            for k,v in r.items(): X[i,F[k]]=v
        X=X[:,(X*np.array([c[w] for w in s.V])[:,None]).sum(0)>=20]; s.X=X; s.p=np.array([c[w] for w in s.V],float); s.p/=s.p.sum(); s.T=[np.array([ix[w] for w in u]) for u in U]
        best=None
        for t in (.03,.1,.2):
            L=0
            for u in s.T: th=s.fit(u[::2],t); L+=s.ll(th,u[1::2])
            if best is None or L>best[0]: best=(L,t)
        s.tau=best[1]; s.gain=best[0]/max(1,sum(len(u[1::2]) for u in s.T)); s.W=[s.prob(s.fit(u,s.tau)) for u in s.T]
    def prob(s,th): e=s.X@th; q=s.p*np.exp(e-e.max()); return q/q.sum()
    def ll(s,th,u): q=s.prob(th); return np.log(q[u]/s.p[u]).sum()
    def fit(s,u,t):
        th=np.zeros(s.X.shape[1]); m=s.X[u].sum(0)
        for _ in range(5):
            q=s.prob(th); mu=q@s.X; H=len(u)*((s.X*q[:,None]).T@s.X-np.outer(mu,mu))+np.eye(len(th))/t**2; th=th+np.linalg.solve(H,m-len(u)*mu-th/t**2)
        return th
    def draw(s,rng): return [[s.V[i] for i in rng.choice(len(s.V),len(u),p=w)] for u,w in zip(s.U,s.W)]
# ---------- measures
stem=lambda w: w[:max(3,len(w)-2)]
KEY={"exact":lambda w:w,"stem":stem}
RARE=.005
def table(U,level="exact"):
    f=KEY[level]; ids={}; a=[];b=[]
    for j,u in enumerate(U):
        for w in u: a.append(ids.setdefault(f(w),len(ids))); b.append(j)
    a=np.array(a); b=np.array(b); N=np.bincount(a); L=np.bincount(b,minlength=len(U)); k,n=np.unique(b.astype(np.int64)*len(N)+a,return_counts=True)
    return list(ids),N,L,k//len(N),k%len(N),n
def cells(U,level="exact",nmin=2):
    V,N,L,u,w,n=table(U,level); T=L.sum(); ok=(n>=nmin)&(N[w]<=max(4,RARE*T)); u,w,n=u[ok],w[ok],n[ok]
    s=-np.log10(np.maximum(binom.sf(n-1,N[w],L[u]/T),1e-30)); return V,N,L,u,w,n,s
STAT=("n2","n3","top","sum3")
def stats(U,level="exact"):
    V,N,L,u,w,n,s=cells(U,level); top=np.zeros(len(L)); np.maximum.at(top,u,s); ok=s>=3
    return np.array([ok.sum()/len(L),(ok&(n>=3)).sum()/len(L),top.mean(),np.maximum(s-3,0)[n>=3].sum()/len(L)])
def common(U):
    """clumping of the words that are not rare: same-page pairs over expected"""
    V,N,L,u,w,n=table(U); T=L.sum(); f=(L/T)**2; c=N>max(4,RARE*T); o=(n*(n-1.))[c[w]].sum(); return o/((N[c]*(N[c]-1.)).sum()*f.sum())
def calibrate(U,rng):
    """how much page copying gives the clumping of common words that this text has"""
    t=common(U); lo,hi=0,.95
    for _ in range(7):
        c=(lo+hi)/2; v=np.mean([common(copier(U,rng,c)) for _ in range(6)])
        if v<t: lo=c
        else: hi=c
    return (lo+hi)/2
def local(U,rng,G):
    """words rotated inside a small group of units (a leaf for pages, a page for paragraphs), so only the exact borders are lost"""
    o=[None]*len(U)
    for g in G:
        q=[w for i in g for w in U[i]]; k=int(rng.integers(len(q))); q=q[k:]+q[:k]; a=0
        for i in g: o[i]=q[a:a+len(U[i])]; a+=len(U[i])
    return o
def groups(ids,unit):
    f=(lambda x:re.match(r"f\d+",x)[0]) if unit=="page" else (lambda x:x); g=[]
    for i,x in enumerate(ids):
        if g and f(ids[g[-1][0]])==f(x): g[-1].append(i)
        else: g.append([i])
    return g
def near(a,b):
    if a==b or abs(len(a)-len(b))>1: return False
    if len(a)==len(b): return sum(x!=y for x,y in zip(a,b))==1
    if len(a)>len(b): a,b=b,a
    return any(b[:i]+b[i+1:]==a for i in range(len(b)))
def shapes(U,S,rng):
    """n; lean: how much nearer the first use sits to the start than the last use to the end (chance percentiles, minus = leans to the start); gap: share of
    neighbouring uses at most 8 words apart over luck; kin: words one sign away on the same page, over the rate elsewhere; share of units with 0, 1, 2+ special words"""
    from math import comb
    le=[];g=[];e=[];k0=k1=0; T=sum(map(len,U)); C=Counter(w for u in U for w in u); K={}
    pct=lambda x,L,n: 1-(comb(L-x,n)+(comb(L-x-1,n) if L-x-1>=n else 0))/2/comb(L,n)
    for j,w,n,N,s,p,r in S:
        L=len(U[j]); le.append(pct(p[0],L,n)-pct(L-1-p[-1],L,n)); g.append(np.mean(np.diff(p)<=8)); e.append(np.mean(np.diff(np.sort(rng.integers(0,L,(60,n)),1),axis=1)<=8))
        if w not in K: K[w]=[x for x in C if near(x,w)]
        c=Counter(U[j]); h=sum(c[x] for x in K[w]); a=sum(C[x] for x in K[w]); k0+=h; k1+=(a-h)*L/(T-L)
    c=Counter(Counter(x[0] for x in S).values()); m=len(U); one=c[1]/m; more=sum(v for k,v in c.items() if k>1)/m
    f=lambda x: round(float(x),3)
    return dict(n=len(S)/m,lean=f(np.mean(le)) if le else 0,gap=f(np.mean(g)/max(np.mean(e),1e-9)) if le else 0,kin=f((k0+.5)/(k1+.5)),none=f(1-one-more),one=f(one),more=f(more))
def test(U,rng,G,R=200,levels=("exact","stem"),fakes=20):
    o={l:stats(U,l) for l in levels}; P={}; F=Flavour(U); c=calibrate(U,rng); info=dict(taste=F.tau,copy=round(c,3),common=round(common(U),2))
    g=dict(shift=lambda:shift(U,rng),local=lambda:local(U,rng,G),deal=lambda:deal(U,rng),taste=lambda:F.draw(rng),copier=lambda:copier(U,rng,c))
    for k in g:
        S={l:[] for l in levels}
        for _ in range(R if k in("shift","local") else R//2):
            X=g[k]()
            for l in levels: S[l].append(stats(X,l))
        for l in levels: A=np.array(S[l]); P[k,l]=((1+(A>=o[l]-1e-12).sum(0))/(len(A)+1),A.mean(0))
    sh={}
    for q in(2,3):
        sh["text",q]=shapes(U,specials(U,"exact",q),rng)
        for k in("taste","copier"): Z=[shapes(X,specials(X,"exact",q),rng) for X in (g[k]() for _ in range(fakes))]; sh[k,q]={f:[round(float(np.mean([z[f] for z in Z])),3),round(float(np.std([z[f] for z in Z])),3)] for f in Z[0]}
    return o,P,info,sh
def specials(U,level="exact",nmin=3):
    """special words: page, word, count here, count in all, score, places, rank on its page"""
    V,N,L,u,w,n,s=cells(U,level,nmin); f=KEY[level]; o=[]
    for j in range(len(U)):
        k=[i for i in np.where(u==j)[0] if s[i]>=3]
        for r,i in enumerate(sorted(k,key=lambda i:-s[i])): o.append((j,V[w[i]],int(n[i]),int(N[w[i]]),float(s[i]),[p for p,x in enumerate(U[j]) if f(x)==V[w[i]]],r))
    return o
def border(U,G,D,rng,R=1000,level="exact"):
    """do repeats of rare words avoid straddling the borders between units? only repeats at most D words apart, only borders inside a group.
    Returns: straddling repeats at the true borders, mean at random borders in the same groups, chance of so few, borders used"""
    f=KEY[level]; N=Counter(f(w) for u in U for w in u); T=sum(map(len,U)); C=[];B=[]
    for g in G:
        q=[f(w) for i in g for w in U[i]]; n=len(q); b=np.cumsum([len(U[i]) for i in g])[:-1]; b=[x for x in b if D<=x<=n-D]
        if not b: continue
        c=np.zeros(n+1); at=defaultdict(list)
        for i,w in enumerate(q):
            if 1<N[w]<=max(4,RARE*T): at[w].append(i)
        for p in at.values():
            for i,x in enumerate(p):
                for y in p[i+1:]:
                    if y-x<=D: c[x+1:y+1]+=1
        C.append(c); B.append(b)
    o=sum(c[b].sum() for c,b in zip(C,B)); r=np.array([sum(c[rng.integers(D,len(c)-D,len(b))].sum() for c,b in zip(C,B)) for _ in range(R)])
    return int(o),round(float(r.mean()),1),round(float((1+(r<=o).sum())/(R+1)),4),sum(map(len,B))
