"""my own loader and simpler measures"""
import re,sys,numpy as np
from collections import Counter,defaultdict
FILES={"ZL":"data/raw/zl/ZL3b-n.txt","IT":"replication/IT2a-n.txt"}
R=[("cth","T"),("ckh","K"),("cph","P"),("cfh","F"),("ch","C"),("sh","S")]
def j(w):
    for a,b in R: w=w.replace(a,b)
    return w
META={}
for l in open(FILES["ZL"],encoding="utf8",errors="replace"):
    m=re.match(r"<(f\w+)>\s*<!(.*?)>",l)
    if m: META[m[1]]=dict(re.findall(r"\$(\w)=(\w)",m[2]))
def load(f,running=True,mn=5,sub=None):
    o=[]
    for l in open(FILES[f],encoding="utf8",errors="replace"):
        m=re.match(r"<((f\w+)\.(\w+)),(\S)(\w)(\w)[^>]*>\s+(.*)",l)
        if not m: continue
        if running and (m[5]!="P" or m[2] in("f57v","f66r","f116v")): continue
        t=m[7]; top="<%>" in t; end="<$>" in t
        t=re.sub(r"<->",".",t); t=re.sub(r"<.*?>","",t); t=re.sub(r"\[(.*?)(:.*?)?\]",r"\1",t); t=re.sub(r"@\d+;","?",t); t=re.sub(r"[{}']","",t)
        w=[j(x) for x in re.split(r"[.,\s]+",t) if x]
        if len(w)<mn: continue
        if sub: w=sub(m[1],w)
        a=META[m[2]]; o.append(dict(id=m[1],page=m[2],w=w,top=top,end=end,g=(a.get("H","?"),a.get("L","?"),a["I"]),sh=a.get("Q","")+a.get("B",m[2])))
    return o
class Bk:
    def __init__(s,L,null="S1"):
        s.L=L; s.n=len(L); s.M=max(len(x["w"]) for x in L); W=[w for x in L for w in x["w"]]; s.N=len(W); V=sorted(set(W)); vi={w:i for i,w in enumerate(V)}; s.V=V
        s.id=np.array([vi[w] for w in W]+[len(V)]); s.li=np.repeat(np.arange(s.n),[len(x["w"]) for x in L]); s.pad=np.full((s.n,s.M),s.N); k=0
        for i,x in enumerate(L): s.pad[i,:len(x["w"])]=range(k,k+len(x["w"])); k+=len(x["w"])
        s.len=np.array([sum("?" not in w for w in x["w"]) for x in L]); pages=list(dict.fromkeys(x["page"] for x in L)); s.pi=np.array([pages.index(x["page"]) for x in L])
        # neighborhood = own block of three pages in the same group
        gp=defaultdict(list)
        for x in L:
            if x["page"] not in gp[x["g"]]: gp[x["g"]].append(x["page"])
        bl={(g,p):(g,z//3) for g,q in gp.items() for z,p in enumerate(q)}
        posi=Counter(); cls=[]; win=[]
        for x in L:
            r=posi[x["page"]]; posi[x["page"]]+=1
            for q in range(len(x["w"])):
                role=0 if q==0 else 2 if q==len(x["w"])-1 else 1
                big=(x["g"],) if x["top"] and role!=1 else bl[x["g"],x["page"]]
                cls.append({"S1":(big,x["top"],role),"S2":(x["page"],x["top"] and role==1,role),"S3":(x["page"],r//10,x["top"] and role==1,role)}[null])
        u={c:i for i,c in enumerate(dict.fromkeys(cls))}; s.c=np.array([u[c] for c in cls]); s.o=np.argsort(s.c,kind="stable")
        # units
        U=Counter(); un=[]
        for w in V: q=set() if "?" in w else {("has",a) for a in w}|{("st",w[0]),("en",w[-1])}|({("st",w[:2]),("en",w[-2:])} if len(w)>2 else set()); un.append(q)
        ct=Counter(W)
        for w,q in zip(V,un):
            for a in q: U[a]+=ct[w]
        s.un=[a for a,b in U.items() if b>=30]; ux={a:i for i,a in enumerate(s.un)}; s.X=np.zeros((len(V)+1,len(s.un)),np.int8)
        for i,q in enumerate(un):
            for a in q:
                if a in ux: s.X[i,ux[a]]=1
        # rate: neighborhood of the line, shrunk to group; opening lines separate
        XT=s.X[s.id[:-1]].astype(np.float32); B=np.array([hash((bl[x["g"],x["page"]],x["top"])) for x in L])[s.li]; G=np.array([hash((x["g"],x["top"])) for x in L])[s.li]; s.rate=np.zeros((s.n,len(s.un)))
        for b in set(B):
            m=B==b; g=G[m][0]; gm=XT[G==g].mean(0); s.rate[np.unique(s.li[m])]=(XT[m].sum(0)+20*gm)/(m.sum()+20)
        s.rate=np.clip(s.rate,1e-4,.99)
        from scipy.stats import binom
        s.tab=lambda k,n,p:-np.log10(np.maximum(binom.sf(k-1,n,p),1e-300))
        # likeness
        DEL=defaultdict(set)
        for i,w in enumerate(V):
            if len(w)>=3 and "?" not in w:
                for q in range(len(w)): DEL["s",q,w[:q]+w[q+1:]].add(i); DEL["d",w[:q]+w[q+1:]].add(i)
                DEL["d",w].add(-i-1)
        s.D=np.zeros((len(V)+1,)*2,np.float32)
        for k,v in DEL.items():
            if k[0]=="s":
                v=list(v)
                for a in v: s.D[a,v]=.5
            else:
                f=[-a-1 for a in v if a<0]
                for a in f:
                    for b in v:
                        if b>=0: s.D[a,b]=s.D[b,a]=.5
        for i,w in enumerate(V): s.D[i,i]=0 if "?" in w else 1
        rng=np.random.default_rng(3); lam=np.zeros(s.n)
        for _ in range(20): lam+=s.rep(s.perm(rng))/20
        n=s.len; pr=n*(n-1)/2+.01; s.lam=np.zeros(s.n)
        for p in range(len(pages)): # page rate, shrunk to all
            m=s.pi==p; s.lam[m]=(lam[m].sum()+.02*200)/(pr[m].sum()+200)*pr[m]
    def perm(s,rng):
        q=np.lexsort((rng.random(s.N),s.c)); p=np.empty(s.N+1,int); p[s.o]=q; p[s.N]=s.N; return p
    def rep(s,p):
        w=s.id[p[s.pad]]; return np.triu(s.D[w[:,:,None],w[:,None,:]],1).sum((1,2))
    def repeats(s,p):
        r=s.rep(p); return np.where(r>s.lam,r*np.log(np.maximum(r,1e-9)/s.lam)-r+s.lam,0)
    def crowd(s,p):
        w=s.id[p[s.pad]]; K=np.zeros((s.n,len(s.un)),np.int16)
        for q in range(s.M): K+=s.X[w[:,q]]
        a,b=np.where(K>=3); ln=(s.X[w].any(2)).sum(1); E=np.zeros(K.shape,np.float32); E[a,b]=s.tab(K[a,b],ln[a],s.rate[a,b]); s.arg=E.argmax(1); return E.max(1)
    def home_setup(s):
        """letter-pair model with sheets held out; bits of own group minus best other"""
        al="^$"+"".join(sorted({c for w in s.V for c in w})); A=len(al); ai={c:i for i,c in enumerate(al)}
        cod=[np.array([ai[a]*A+ai[b] for a,b in zip("^"+w,w+"$")]) for w in s.V]; G=sorted({x["g"] for x in s.L},key=str); cg=Counter(x["g"] for x in s.L); G=[g for g in G if cg[g]>=100]; s.G=G
        sh=[x["sh"] for x in s.L]; C=defaultdict(lambda:np.zeros(A*A))
        for i,x in enumerate(s.L):
            for w in x["w"]:
                if "?" not in w: np.add.at(C[sh[i],x["g"]],cod[int(np.searchsorted(s.V,w))],1)
        tot={g:sum(v for (a,b),v in C.items() if b==g) for g in G}; T=sum(tot.values()); s.B=np.zeros((s.N+1,len(G))); s.og=np.array([G.index(x["g"]) if x["g"] in G else -1 for x in s.L])
        for S in set(sh):
            P=[]
            base=(T-sum(C[S,g] if (S,g) in C else 0 for g in G)).reshape(A,A); uni=(base.sum(0)+.5)/(base.sum()+.5*A); b2=(base+5*uni)/(base.sum(1,keepdims=True)+5)
            for g in G: c=(tot[g]-(C[S,g] if (S,g) in C else 0)).reshape(A,A); P.append(-np.log2((c+20*b2)/(c.sum(1,keepdims=True)+20)).ravel())
            for k in np.where(np.array([sh[i]==S for i in s.li]))[0]:
                w=s.V[s.id[k]]
                if "?" not in w: s.B[k]=[p[cod[s.id[k]]].sum() for p in P]
    def home(s,p):
        b=s.B[p[s.pad]].sum(1); own=np.where(s.og>=0,b[np.arange(s.n),s.og],0); b[np.arange(s.n),s.og]=1e9; r=own-b.min(1); s.harg=b.argmin(1); r[s.og<0]=-1e9; return r
