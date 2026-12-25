from lib import *
def lev(a,b,cap=9):
    p=list(range(len(b)+1))
    for i,x in enumerate(a,1):
        q=[i]
        for j,y in enumerate(b,1): q.append(min(p[j]+1,q[-1]+1,p[j-1]+(x!=y)))
        p=q
    return p[-1]
def groups(V,k,mode,seed=1):
    """list of groups of forms. mode twin: same first and last sign, nearest by edits; rand: any; cls1/cls2: whole class"""
    c=collections.Counter(flat(V)); ty=[w for w,_ in c.most_common()]
    if mode=="rand": 
        r=random.Random(seed); b=[]; # neighbours in frequency, shuffled, so that the counts stay alike
        for i in range(0,len(ty),60): x=ty[i:i+60]; r.shuffle(x); b+=x
        G=[b[i:i+k] for i in range(0,len(b),k)]
    elif mode[:3]=="cls":
        e=int(mode[3]); g=collections.defaultdict(list); [g[w[:e],w[-e:],min(len(w),e)].append(w) for w in ty]; G=list(g.values())
    elif k==1: G=[[w] for w in ty]
    else:
        g=collections.defaultdict(list); [g[w[0],w[-1]].append(w) for w in ty]; G=[]
        for x in g.values():
            while x: h=x.pop(0); y=sorted(x[:400],key=lambda w:lev(h,w))[:k-1]; [x.remove(w) for w in y]; G.append([h]+y)
    G.sort(key=lambda g:-sum(c[w] for w in g)); return G,c
def qmap(src,V,G,c,seed):
    """real word sequence -> forms, by place in the ranked word counts, so the Voynich word counts come out"""
    r=random.Random(seed); s=collections.Counter(src); n=len(src); a=0; iv={}
    ks=list(s); r.shuffle(ks); ks.sort(key=lambda w:-s[w])
    for w in ks: iv[w]=(a,a+s[w]); a+=s[w]
    cum=np.cumsum([sum(c[w] for w in g) for g in G]); N=cum[-1]; o=[]
    for w in src:
        x,y=iv[w]; g=G[int(np.searchsorted(cum,(x+r.random()*(y-x))*N/n,side="right"))]; o.append(r.choices(g,[c[z] for z in g])[0])
    return like(o,V)
def rmap(src,V,seed):
    r=random.Random(seed); ty=[w for w,_ in collections.Counter(flat(V)).most_common()]; s=[w for w,_ in collections.Counter(src).most_common()]
    m={w:(ty[i] if i<len(ty) else r.choice(ty[len(ty)//2:])) for i,w in enumerate(s)}; return like([m[w] for w in src],V)
def filler(T,V,f,seed):
    r=random.Random(seed); a=iter(flat(T)); v=flat(V); return [[next(a) if r.random()<f else r.choice(v) for _ in x] for x in T]
def lines(T,V,f,seed):
    r=random.Random(seed); S=seam(V,seed+50); n=len(T); k=20; return [T[i] if ((i//k)*f)%1<f and int((i//k)*f)!=int((i//k-1)*f) else S[i] for i in range(n)]
SRC={"egerton":"latin_herbarium_egerto","torrella":"latin_torrella_imagini","vienna4135":"Vienna_4135_Latin","dutch":"Brussels_3093-95_Dutch"}
def build(sn,V,vers,seed=1):
    src=flat(T4(SRC[sn]))[:sum(map(len,V))]; o={}
    for v in vers:
        if v=="T1": t=rmap(src,V,seed)
        elif v[0]=="Q": t=qmap(src,V,*GR(V,v),seed)
        elif v[0]=="F": t=filler(rmap(src,V,seed),V,int(v[1:])/100,seed)
        elif v[0]=="L": t=lines(rmap(src,V,seed),V,int(v[1:])/100,seed)
        o[f"{sn}_{v}"]=t
    return o
_g={}
def GR(V,v):
    key=(len(flat(V)),v)
    if key not in _g: _g[key]=groups(V,*{"Q1":(1,"twin"),"Q3":(3,"twin"),"Q5":(5,"twin"),"Q3r":(3,"rand"),"QC2":(0,"cls2"),"QC1":(0,"cls1")}[v])
    return _g[key]
