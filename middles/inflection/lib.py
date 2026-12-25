"""Loaders, disguises, fakes, cutting rules, tests A (agreement), B (stem families), C (topic). Rules: PROTOCOL.md. Run from the project folder."""
import sys,re,os,unicodedata,random,collections
sys.path.insert(0,"pixels")
import numpy as np
from collections import Counter,defaultdict
RAW="data/raw/"; MB=RAW+"medieval_books/"; BI="guides/texts/bible/"
# ---------- pages: list of (page, scribe, section, [ [words] ]) ; paragraph top lines already dropped
def voy(tr="ZL",drop_top=True):
    from make import join
    raw=open(RAW+"zl/ZL3b-n.txt",encoding="utf8",errors="replace").read()
    meta={m[1]:dict(re.findall(r"\$(\w)=(\w)",m[2])) for m in re.finditer(r"(?m)^<(f[^.>,\s]+)>\s*<!([^>]*)>",raw)}
    if tr!="ZL": raw=open("replication/IT2a-n.txt",encoding="utf8",errors="replace").read()
    P=[];cur=None
    for l in raw.split("\n"):
        m=re.match(r"<(f[^.>,\s]+)>",l)
        if m: cur=(m[1],[]); P.append(cur); continue
        m=re.match(r"<f[^>]*?,[@+*=&~/!]*(P\w*)[^>]*>\s*(.*)",l)
        if not m or cur is None: continue
        t=m[2]; top="<%>" in t; t=re.sub(r"<->",".",t); t=re.sub(r"<[^>]*>","",t); t=re.sub(r"\[([^:\]]*):[^\]]*\]",r"\1",t); t=re.sub(r"@\d+;","?",t); t=re.sub(r"[{}'!]","",t); q=[join(x) for x in re.split(r"[.,\s]+",t) if x]
        if q and not (top and drop_top): cur[1].append(q)
    return [(n,meta[n].get("H","?")+meta[n].get("L","?"),meta[n].get("I","?"),L) for n,L in P if n in meta and sum(map(len,L))>=20]
def pick(P,hs): return [p for p in P if p[1] in hs]
def pour(P,src):
    o=[];i=0
    for n,h,s,L in P:
        q=[]
        for l in L: q.append(src[i:i+len(l)]); i+=len(l)
        o.append((n,h,s,q))
    assert i<=len(src),(i,len(src)); return o
size=lambda P:sum(len(l) for p in P for l in p[3])
def words(t):
    t=re.sub(r"[-¬]\s*\n\s*","",t.lower().replace("&"," e ")); t="".join(c for c in unicodedata.normalize("NFC",t)); return re.findall(r"[^\W\d_]+",t)
def med(f): return words(open(MB+f+".txt",encoding="utf8",errors="ignore").read())
def tess(p): return [w for l in open(p,encoding="utf8",errors="replace") for w in words(re.sub(r"<.*?>","",l))]
def bible(l,want):
    t=open(BI+l+".xml",encoding="utf8",errors="replace").read(); return [w for m in re.finditer(r'<seg id=["\']b\.([A-Z0-9]+)\.\d+\.\d+["\'][^>]*>(.*?)</seg>',t,re.S) if m[1] in want for w in words(m[2])]
NT=("MAT","MAR","LUK","JOH","ACT")
def mid(w,n,at=.5):
    i=int((len(w)-n)*at); assert i>=0,(len(w),n); return w[i:i+n]
def scribal(f): return [w for w in open(f"recut/texts2/{f}.txt",encoding="utf8").read().split() if re.search(r"\w",w)]
BOOKS={ # name: (family, loader)
 "Latin herbal":("Latin",lambda:med("latin_herbarium_egerton747")),"Latin Scot astrology":("Latin",lambda:med("latin_michael_scot_liber_introductorius")),"Latin Platearius":("Latin",lambda:med("latin_platearius_practica")),"Latin Bacon":("Latin",lambda:med("latin_bacon_secretum_secretorum")),"Latin Pliny":("Latin",lambda:tess("guides/texts/pliny26-30.tess")),"Latin Celsus":("Latin",lambda:[w for i in(1,2,3,4,5) for w in tess(f"guides/texts/celsus{i}.tess")]),"Latin Vulgate gospels":("Latin",lambda:bible("Latin",NT)),"Latin verse Aegidius":("Latin",lambda:med("latin_aegidius_corboliensis_medicaminum")),
 "Italian Crescenzi":("Italian",lambda:med("italianmed_crescenzi_libro_sesto_orti_erbe_volgarizzamento")),"Italian gospels":("Italian",lambda:bible("Italian",NT)),"Castilian Lilio":("Castilian",lambda:med("castilian_lilio_medicina_gordonio")),"Castilian lapidary":("Castilian",lambda:med("castilian_lapidario_alfonso_x")),
 "German gospels":("German",lambda:bible("German",NT)),"English gospels":("English",lambda:bible("English",NT)),"Finnish gospels":("Finnish",lambda:bible("Finnish",NT)),"Hungarian gospels":("Hungarian",lambda:bible("Hungarian",NT)),"Turkish gospels":("Turkish",lambda:bible("Turkish",NT)),"Old Turkish Korkut":("Turkish",lambda:words(open(RAW+"old_turkish/turkish_dede_korkut_dresden.txt",encoding="utf8").read())),
 "Latin as written, abbreviated (Vienna 4135)":("Latin",lambda:scribal("vienna4135_aswritten")),"German as written (Vienna 2875)":("German",lambda:scribal("vienna_2875_german")),"French as written (Paris 412)":("French",lambda:scribal("paris_fr_412_french"))}
# ---------- disguises
def spell(w,seed): # three common letters get a second form half the time, 1 in 10 doubled, 1 in 8 a null
    r=random.Random(seed); c=[x for x,_ in Counter("".join(w)).most_common(10)]; a=r.sample(c,3); new=dict(zip(a,"ABD")); o=[]
    for x in w:
        y=""
        for s in x:
            t=new[s] if s in new and r.random()<.5 else s; y+=t
            if r.random()<.1: y+=t
            if r.random()<.125: y+="N"
        o.append(y)
    return o
def abbrev(w,seed,p=.7): # heavy medieval abbreviation, each mark used 7 times in 10
    r=random.Random(seed); R=[("orum$","4"),("arum$","4"),("rum$","4"),("us$","9"),("^con","9"),("^com","9"),("que$","q3"),("bus$","b3"),("et$","z"),("tur$","t2"),("er","7"),("pro","8"),("prae|pre","6"),("per|par","5"),("ra","0"),("m$","~"),("n(?=[^aeiou])","~"),("m(?=[pbm])","~"),("is$","&"),("it$","t!"),("unt$","~t")]; o=[]
    for x in w:
        for a,b in R:
            if len(x)>2 and r.random()<p: x=re.sub(a,b,x)
        o.append(x)
    return o
def merge(w,k=12): # commonest neighbouring sign pairs become single signs, over and over: shorter words, as joined Voynich signs give
    V=Counter(w); S={x:tuple(x) for x in V}
    for i in range(k):
        c=Counter()
        for x,n in V.items():
            for a in zip(S[x],S[x][1:]): c[a]+=n
        p=c.most_common(1)[0][0]; z=chr(0xE000+i)
        for x in V:
            t=S[x]; u=[]; j=0
            while j<len(t):
                if t[j:j+2]==p: u.append(z); j+=2
                else: u.append(t[j]); j+=1
            S[x]=tuple(u)
    return ["".join(S[x]) for x in w]
# ---------- fakes, trained on the pages P they imitate
def draw(r,c): return r.choices(list(c),list(c.values()))[0]
def f_parts(P,seed,pagemix=.5): # start from previous last sign (or line start), middle from start, ending from last sign before it and line place; each part drawn from own page half the time
    r=random.Random(seed); T=defaultdict(Counter); O=[]
    def each(l):
        for j,w in enumerate(l): yield j,w,cut_blunt(w),("^" if j==0 else l[j-1][-1]),(0 if j==0 else 2 if j==len(l)-1 else 1)
    for n,h,s,L in P:
        for l in L:
            for j,w,(a,m,e),pv,pl in each(l):
                b=(a+m)[-1:]
                for g in((h,),(h,n)): T[g+("s",pv)][a]+=1; T[g+("m",a,len(w)>2)][m]+=1; T[g+("e",b,pl)][e]+=1; T[g+("l",a)][len(w)>2]+=1
    def d(h,n,*k):
        if (h,)+k not in T: k=("s","^") # a sign never seen before a space inside a line
        c=T.get((h,n)+k)
        return draw(r,c if c and r.random()<pagemix else T[(h,)+k])
    for n,h,s,L in P:
        q=[]
        for l in L:
            o=[]
            for j in range(len(l)):
                a=d(h,n,"s","^" if j==0 else o[-1][-1]); m=d(h,n,"m",a,d(h,n,"l",a)); k=("e",(a+m)[-1:],0 if j==0 else 2 if j==len(l)-1 else 1)
                if (h,)+k not in T: k=k[:2]+(1,)
                e=d(h,n,*k) if (h,)+k in T else ""
                o.append(a+m+e)
            q.append(o)
        O.append((n,h,s,q))
    return O
def f_chain(P,seed,k=3): # each sign from the last k signs, running on across spaces
    r=random.Random(seed); T=defaultdict(Counter); O=[]
    for n,h,s,L in P:
        for l in L:
            t="^"*k+" ".join(l)+" "
            for i in range(k,len(t)): T[h,t[i-k:i]][t[i]]+=1
    for n,h,s,L in P:
        q=[]
        for l in L:
            t="^"*k; c=0
            while c<len(l):
                g=t[-k:] if (h,t[-k:]) in T else "^"*k if t[-1] in " ^" else None; x=draw(r,T[h,g]) if g else " "
                if x==" " and t[-1] in " ^": continue
                t+=x; c+=x==" "
            q.append(t[k:].split())
        O.append((n,h,s,q))
    return O
def f_copy(P,seed,p=.45,back=25): # f_parts, but a word is often a recent word, whole or with one part changed
    r=random.Random(seed); B=f_parts(P,seed+1000); pools=defaultdict(list); O=[]
    for n,h,s,L in P:
        for l in L:
            for w in l:
                for j,x in enumerate(cut_blunt(w)): pools[h,j].append(x)
    for n,h,s,L in B:
        q=[]; past=[]
        for l in L:
            o=[]
            for w in l:
                if past and r.random()<p:
                    w=past[-min(len(past),1+int(r.expovariate(1/8))%back)]; c=list(cut_blunt(w)); u=r.random()
                    if u<.75: j=r.choice((0,1,2)); c[j]=r.choice(pools[h,j]); w="".join(c) or w
                o.append(w); past.append(w)
            q.append(o)
        O.append((n,h,s,q))
    return O
# ---------- cutting rules: word -> (start, middle, ending)
def cut_blunt(w): return (w[:1],w[1:-2],w[-2:]) if len(w)>3 else (w[:1],"",w[1:])
def cut_last(w): return (w[:1],w[1:-1],w[-1:]) if len(w)>1 else (w,"","")
def learn(ws,it=25,A=3): # each different word once; start and ending 0 to 3 signs, middle at least 1; parts reused often are cheap
    V=list(dict.fromkeys(ws)); L=Counter("".join(V)); N=sum(L.values()); stop=len(V)/N; g=lambda m:np.prod([L[c]/N for c in m])*(1-stop/(1+stop))**len(m)*stop
    S={w:[(w[:i],w[i:len(w)-j],w[len(w)-j:]) for i in range(0,min(A,len(w)-1)+1) for j in range(0,min(A,len(w)-1-i)+1)] for w in V}; G={}
    def base(x):
        if x not in G: G[x]=g(x)
        return G[x]
    C=[Counter() for _ in range(3)]; Q={w:np.ones(len(S[w]))/len(S[w]) for w in V}; n=len(V); al=(5.,50.,5.); B={w:np.array([[al[j]*base(c[j]) for j in range(3)] for c in S[w]]) for w in V}
    for w in V:
        for c,q in zip(S[w],Q[w]):
            for j in range(3): C[j][c[j]]+=q
    for t in range(it): # one word at a time, its own vote left out
        for w in V:
            for c,q in zip(S[w],Q[w]):
                for j in range(3): C[j][c[j]]-=q
            p=np.prod(np.array([[max(C[j][c[j]],0) for j in range(3)] for c in S[w]])+B[w],1); p/=p.sum(); Q[w]=p
            for c,q in zip(S[w],p):
                for j in range(3): C[j][c[j]]+=q
    return {w:S[w][int(np.argmax(Q[w]))] for w in V}
def cutter(P,rule):
    if rule=="blunt": return cut_blunt
    if rule=="last": return cut_last
    d={}
    for h in dict.fromkeys(p[1] for p in P): d.update({(h,w):c for w,c in learn([w for p in P if p[1]==h for l in p[3] for w in l if ok(w)]).items()})
    return d
ok=lambda w:not re.search(r"[?*]",w)
idx=lambda a:np.unique(np.array(a,dtype=object).astype(str),return_inverse=True)[1]
class Tok: # flat words with their places; edge words of the line and unreadable words are kept only as gaps
    def __init__(s,P,rule):
        c=cutter(P,rule); R=[]; ln=0
        for pi,(n,h,sec,L) in enumerate(P):
            for li,l in enumerate(L):
                for j,w in enumerate(l):
                    if 0<j<len(l)-1 and ok(w):
                        x=c[h,w] if isinstance(c,dict) else c(w); R.append((pi,h,sec,ln,j,0 if j==1 else 1 if j==len(l)-2 else 2)+tuple(x)+(w,li))
                ln+=1
        s.R=R; s.n=len(R); z=list(zip(*R)); s.page=np.array(z[0]); s.h=np.array(z[1]); s.sec=np.array(z[2]); s.line=np.array(z[3]); s.pos=np.array(z[4]); s.place=np.array(z[5]); s.a,s.m,s.e,s.w=z[6:10]
        s.stem=[f"{h}|{a}|{m}" for h,a,m in zip(s.h,s.a,s.m)]
        at={(l,j):i for i,(l,j) in enumerate(zip(s.line,s.pos))}; s.pairs={}
        for d in(1,2,3): s.pairs[d]=np.array([(i,at[l,j+d]) for (l,j),i in at.items() if (l,j+d) in at])
        # far control: a word three lines on in the same page
        pl={(p,r[10],j):i for i,(p,r,j) in enumerate(zip(s.page,R,s.pos))}; s.pairs["far"]=np.array([(i,pl[p,l+3,j]) for (p,l,j),i in pl.items() if (p,l+3,j) in pl])
def mover(strata,logf,e,rng): # random swaps of endings among words of one stratum; logf[word, ending] = how much its page and place favour it
    e=e.copy(); n=len(e)
    while True:
        o=np.lexsort((rng.random(n),strata)); st=strata[o]; s=int(rng.integers(2)); i=np.arange(0,n-1)
        same=st[:-1]==st[1:]; first=np.r_[True,~same]; start=np.maximum.accumulate(np.where(first,np.arange(n),0)); k=(np.arange(n)-start)%2
        i=i[same&(k[:-1]==s)]; x=o[i]; y=o[i+1]; q=logf[x,e[y]]+logf[y,e[x]]-logf[x,e[x]]-logf[y,e[y]]; g=np.log(rng.random(len(x)))<q; x=x[g]; y=y[g]; e[x],e[y]=e[y].copy(),e[x].copy()
        yield e
def factor(G,E,K,exp,k=10.): # page (or place) liking for each ending, beyond what the stems there explain
    g=idx(G); n=g.max()+1; O=np.zeros((n,K)); np.add.at(O,(g,E),1); X=np.zeros((n,K)); np.add.at(X,g,exp); p=np.bincount(E,minlength=K)/len(E); return np.log((O+k*p)/(X+k*p))[g]
def testA(T,sims=150,seed=0,top=24,thin=12):
    rng=np.random.default_rng(seed); names=[x for x,_ in Counter(T.e).most_common(top)]; ix={x:i for i,x in enumerate(names)}; K=len(names)+1; E=np.array([ix.get(x,K-1) for x in T.e]); st=idx(T.stem)
    S=np.zeros((st.max()+1,K)); np.add.at(S,(st,E),1); exp=(S/S.sum(1,keepdims=True))[st]
    hp=[f"{a}{b}" for a,b in zip(T.h,T.place)]; lf=factor(T.page,E,K,exp)+factor(hp,E,K,exp,3.); mv=mover(st,lf,E,rng)
    for _ in range(80): next(mv)
    Z=[]
    for _ in range(sims):
        for _ in range(thin): e=next(mv)
        Z.append(e.copy())
    near=np.zeros((K,K),bool)
    for i,a in enumerate(names):
        for j,b in enumerate(names): near[i,j]=i!=j and (bool(set(a)&set(b)) or a=="" or b=="")
    diag=np.eye(K,dtype=bool); diag[-1,-1]=False; near[-1,:]=near[:,-1]=True; near[-1,-1]=True; un=~(diag|near); o={"move":float(np.mean([len(set(np.nonzero(S[t])[0]))>1 for t in st]))}
    def tab(a,b): return np.bincount(a*K+b,minlength=K*K).reshape(K,K).astype(float)
    def fitted(N,O): # N adjusted to O's totals and to every same or look-alike cell: what sameness alone would give
        X=N.copy(); fr=diag|near; X[fr]=O[fr]; R=O.sum(1); C=O.sum(0); r=R-(O*fr).sum(1); c=C-(O*fr).sum(0); Y=np.where(fr,0,N)
        for _ in range(25): Y*=(r/np.maximum(Y.sum(1),1e-9))[:,None]; Y*=c/np.maximum(Y.sum(0),1e-9)
        return Y
    for d,pr in T.pairs.items():
        i,j=pr.T; n=len(pr); O=tab(E[i],E[j]); W=np.array([tab(E[i],z[j]) for z in Z]); N=W.mean(0)
        def stats(X):
            Y=fitted(N+.02,X); u=((X-Y)**2/(Y+.5))[un].sum(); return np.array([((X-N)**2/(N+.5)).sum(),(X-N)[diag].sum(),u])
        t=stats(O); q=np.array([stats(x) for x in W]); m,s=q.mean(0),q.std(0)+1e-9; z=(t-m)/s; r=(O-N)/np.sqrt(N+.5); top_=[(names[a] if a<K-1 else "*",names[b] if b<K-1 else "*",round(float(r[a,b]),1)) for a,b in zip(*np.unravel_index(np.argsort(-r*un,axis=None)[:4],r.shape))]
        o[d]=dict(n=n,all=z[0],bits=(t[0]-m[0])/(2*np.log(2)*n),same=z[1],samepc=100*t[1]/n,unlike=z[2],ubits=(t[2]-m[2])/(2*np.log(2)*n),top=top_)
    return o
def testB(T,sims=200,seed=0,top=40,tail=2):
    """Which endings share stems, over different words only; endings per stem, stems per ending and the last `tail` signs of the stem held."""
    rng=random.Random(seed); C=Counter(); seen={(s,e) for s,e in zip(T.stem,T.e)}
    for s,e in seen: C[e]+=1
    names=[x for x,_ in C.most_common(top)]; ix={x:i for i,x in enumerate(names)}; D=defaultdict(set)
    for s,e in seen:
        if e in ix: D[s].add(ix[e])
    K=len(names); stems=sorted(D); G=defaultdict(list)
    for i,s in enumerate(stems):
        h,a,m=s.split("|"); G[h,(a+m)[-tail:]].append(i)
    X=[set(D[s]) for s in stems]; G=[g for g in G.values() if len(g)>1]
    def co(X):
        M=np.zeros((len(X),K));
        for i,x in enumerate(X): M[i,list(x)]=1
        return M.T@M
    def sweep(X):
        for g in G:
            rng.shuffle(g)
            for a,b in zip(g[::2],g[1::2]):
                A,B=X[a],X[b]; I=A&B; U=list((A|B)-I); na=len(A)-len(I)
                if na and na<len(U): rng.shuffle(U); X[a]=I|set(U[:na]); X[b]=I|set(U[na:])
    O=co(X);
    for _ in range(40): sweep(X)
    W=[]
    for _ in range(sims):
        for _ in range(4): sweep(X)
        W.append(co(X))
    W=np.array(W); u=np.triu_indices(K,1); mu,sd=W.mean(0)[u],W.std(0)[u]; g=(mu>.5)&(sd>.3); f=lambda x:(((x[u]-mu)[g]/sd[g])**2).mean() if g.any() else 0.
    t=f(O); q=np.array([f(w) for w in W]); r=np.where(g,(O[u]-mu)/np.maximum(sd,.3),0); k=np.argsort(-r)[:5]
    return dict(z=(t-q.mean())/(q.std()+1e-9),score=t-q.mean(),multi=sum(len(D[s])>1 for s in stems),pairs=int(g.sum()),top=[(names[u[0][a]],names[u[1][a]],int(O[u][a]),round(float(mu[a]),1)) for a in k])
def mi(a,b,nb):
    c=np.bincount(a*nb+b); c=c[c>0]; return (c*np.log2(c)).sum()/len(a)
def testC(T,sims=150,seed=0):
    """Page news in a part, other parts held: swap that part among words alike in everything else. Section news: whole pages dealt to sections."""
    rng=np.random.default_rng(seed); o={}; P=T.page; nP=P.max()+1; F={"start":T.a,"middle":T.m,"ending":T.e}; ps=[f"{h}{x}" for h,x in zip(T.h,T.place)]
    for k in F:
        x=idx(F[k]); st=idx(["|".join(z) for z in zip(T.h,*[F[j] for j in F if j!=k])]); lf=np.zeros((T.n,1)); mv=mover(st,np.zeros((T.n,x.max()+1),np.float32),x,rng)
        for _ in range(40): next(mv)
        t=mi(x,P,nP); q=[]
        for _ in range(sims):
            for _ in range(6): e=next(mv)
            q.append(mi(e,P,nP))
        o[k]=(t-np.mean(q),(t-np.mean(q))/(np.std(q)+1e-12))
    o["stem share"]=o["middle"][0]/(max(o["middle"][0],0)+max(o["ending"][0],0)+1e-12); return o
def testS(T,sims=1000,seed=0,least=5):
    """Do two pages of one subject share a part more than two pages of different subjects (same scribe)? Share-outs corrected for page size, rare parts weighted up; whole pages dealt afresh."""
    rng=np.random.default_rng(seed); hs=[(T.h[T.page==p][0],T.sec[T.page==p][0]) if (T.page==p).any() else ("","") for p in range(T.page.max()+1)]; c=Counter(hs); good=[x for x in c if x[0] and c[x]>=least]; good=[x for x in good if sum(y[0]==x[0] for y in good)>1]
    if not good: return None
    pp=[p for p,x in enumerate(hs) if x in good]; lab=np.array([good.index(hs[p]) for p in pp]); g=np.array([hs[p][0] for p in pp]); at=np.full(len(hs),-1); at[pp]=np.arange(len(pp)); o={}
    for k,F in (("start",T.a),("middle",T.m),("ending",T.e)):
        x=idx(F); q=at[T.page]; ke=q>=0; M=np.zeros((len(pp),x.max()+1)); np.add.at(M,(q[ke],x[ke]),1); n=M.sum(1); S=np.zeros((len(pp),)*2)
        for h in set(g):
            i=np.where(g==h)[0]; m=M[i]; f=m.sum(0)/m.sum(); m=m[:,f>0]; f=f[f>0]; z=(m-n[i][:,None]*f)/np.sqrt(f); S[np.ix_(i,i)]=z@z.T
        w=np.outer(n,n)*(g[:,None]==g[None]); np.fill_diagonal(S,0); np.fill_diagonal(w,0)
        def st(l): s=l[:,None]==l[None]; return (S*s).sum()/(w*s).sum()-(S*~s).sum()/(w*~s).sum()
        t=st(lab); Q=[]
        for _ in range(sims):
            l=lab.copy()
            for h in set(g): i=np.where(g==h)[0]; l[i]=l[rng.permutation(i)]
            Q.append(st(l))
        o[k]=(t,(t-np.mean(Q))/(np.std(Q)+1e-12))
    return o
def line(name,P,rule,seed=0,A=True):
    T=Tok(P,rule); s=f"{name:46s} {rule:7s} n={T.n:5d}"
    if A:
        a=testA(T,seed=seed); s+=f" move {a['move']:.2f} | A "+" ; ".join(f"d{d}: all {a[d]['all']:5.1f} ({1000*a[d]['bits']:4.0f}mb) same {a[d]['same']:5.1f} ({a[d]['samepc']:+.1f}%) unlike {a[d]['unlike']:5.1f} ({1000*a[d]['ubits']:4.0f}mb)" for d in(1,2,3,"far"))
    b=testB(T,seed=seed); s+=f" | B tail2 z {b['z']:5.1f} score {b['score']:.2f} pairs {b['pairs']}"; b1=testB(T,seed=seed,tail=1); s+=f", tail1 z {b1['z']:5.1f} score {b1['score']:.2f}"
    c=testC(T,seed=seed); s+=" | C page "+" ".join(f"{k} {1000*c[k][0]:4.0f}mb z{c[k][1]:5.1f}" for k in("start","middle","ending"))+f" stem share {c['stem share']:.2f}"
    S=testS(T,seed=seed)
    if S: s+=" | section "+" ".join(f"{k} {1000*S[k][0]:4.0f}mb z{S[k][1]:5.1f}" for k in("start","middle","ending"))
    if A: s+="\n"+" "*20+"d1 unlike pairs "+str(a[1]["top"])+" d2 "+str(a[2]["top"])+" | families "+str(b["top"])+" | endings "+" ".join(f"{x or '-'}" for x,_ in Counter(T.e).most_common(14))
    return s
