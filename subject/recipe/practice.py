"""Texts whose answer is known, poured into the Voynich's own sheet sizes. N = one subject, S = subject change, G = recipe/spelling change, B = both.
Voynich words are used only as a stock from which fakes are made; picture kinds are never compared here."""
import sys,time,json
from books import *
from vload import units
SH={"s1":units("1","A","HP",quire=True),"s2":units("2","B","HB",quire=False)}  # {name:(words,...)}; kinds dropped below
GEO={"s1":(9,3,500),"s2":(5,5,340)} # sheets in section 0, section 1, words kept a sheet
def lens(g): a,b,c=GEO[g]; return [c]*(a+b),np.array([0]*a+[1]*b)
def stock(g): return [w for u in SH[g] for w in u]
def tilt(U,y,F,ix,th,rng):
    """redraw each sheet from its own words, favouring traits by section: a shifted recipe over real words"""
    o=[]
    for u,s in zip(U,y): p=np.exp((1 if s else -1)*F[[ix[w] for w in u]]@th/2); o.append([u[i] for i in rng.choice(len(u),len(u),p=p/p.sum())])
    return o
def theta(F,V,rng,size):
    k=rng.random(F.shape[1])<.25; th=k*rng.normal(0,1,F.shape[1]); e=F@th; return th*size/e.std()
def split(w):
    n=len(w)
    return (w,"","") if n==1 else (w[0],"",w[1]) if n==2 else (w[:1],w[1:-2],w[-2:]) if n<6 else (w[:2],w[2:-2],w[-2:])
def slot(g,y,L,rng,size):
    """words built from a start, a middle that suits it, an end that suits the middle; each table's odds nudged at random in section 1"""
    S=[split(w) for w in stock(g)]; A=Counter(a for a,_,_ in S); AB={};BC={}
    for a,b,c in S: AB.setdefault(a,Counter())[b]+=1; BC.setdefault(b[-1:],Counter())[c]+=1
    nud=[{},{},{}]
    def pick(C,j,s): 
        K=list(C); p=np.array([C[k] for k in K],float)
        if s: p*=np.exp([nud[j].setdefault(k,rng.normal(0,size)) for k in K])
        return K[rng.choice(len(K),p=p/p.sum())]
    o=[]
    for s,l in zip(y,L):
        u=[]
        for _ in range(l): a=pick(A,0,s); b=pick(AB[a],1,s); u.append(a+b+pick(BC[b[-1:]],2,s))
        o.append(u)
    return o
def letters(g,y,L,rng,size):
    """words written sign by sign, each sign chosen from the two before; odds nudged in section 1"""
    T={}
    for w in stock(g):
        x="^^"+w+"$"
        for i in range(2,len(x)): T.setdefault(x[i-2:i],Counter())[x[i]]+=1
    nud={}; tab={}
    for s in(0,1):
        for c,C in T.items(): K=list(C); p=np.array([C[k] for k in K],float); p=p*np.exp([nud.setdefault((c[1],k),rng.normal(0,size)) for k in K]) if s else p; tab[s,c]=(K,np.cumsum(p/p.sum()))
    o=[]
    for s,l in zip(y,L):
        u=[]
        while len(u)<l:
            x="^^"
            while x[-1]!="$" and len(x)<14: K,p=tab[s,x[-2:]]; x+=K[min(len(K)-1,np.searchsorted(p,rng.random()))]
            if len(x)>3 : u.append(x[2:].rstrip("$"))
        o.append(u)
    return o
def copy(g,y,L,rng,size):
    """copying machine: each word is an earlier one from the last 150 on the sheet (or a stock word), often changed by one sign; the section sets which changes are liked"""
    st=stock(g); al=sorted(set("".join(st))); base=Counter("".join(st)); q=np.array([base[a] for a in al],float); prob={0:q/q.sum()}; r=q*np.exp(rng.normal(0,size,len(al))); prob[1]=r/r.sum(); en=Counter(w[-1] for w in st); 
    ok={w[i:i+2] for w in ["^"+w+"$" for w in st] for i in range(len(w)-1)}; o=[]
    for s,l in zip(y,L):
        u=[st[i] for i in rng.integers(0,len(st),40)]
        while len(u)<l+40:
            w=u[-rng.integers(1,min(len(u),150)+1)] if rng.random()<.75 else st[rng.integers(len(st))]
            if rng.random()<.5:
                for _ in range(6):
                    i=rng.integers(len(w)+1); a=al[rng.choice(len(al),p=prob[s])]; v=w[:i]+a+w[i+(rng.random()<.6):]; x="^"+v+"$"
                    if len(v)<11 and all(x[j:j+2] in ok for j in range(len(x)-1)): w=v; break
            u.append(w)
        o.append(u[40:])
    return o
def longcopy(g,y,L,rng,back,z=0):
    """meaningless, SAME recipe in both sections, but each section copies from its own earlier pages: word favourites pile up by section without any subject"""
    st=stock(g); al=sorted(set("".join(st))); base=Counter("".join(st)); q=np.array([base[a] for a in al],float); q/=q.sum(); ok={w[i:i+2] for w in ["^"+w+"$" for w in st] for i in range(len(w)-1)}; o=[None]*len(y)
    for s in(0,1):
        u=[st[i] for i in rng.integers(0,len(st),150)]
        for k in np.flatnonzero(np.array(y)==s):
            a0=len(u)
            while len(u)<a0+L[k]:
                w=u[-rng.integers(1,min(len(u),back)+1)] if rng.random()<.75 else st[rng.integers(len(st))]
                if rng.random()<.4:
                    for _ in range(6):
                        i=rng.integers(len(w)+1); v=w[:i]+al[rng.choice(len(al),p=q)]+w[i+(rng.random()<.6):]; x="^"+v+"$"
                        if len(v)<11 and all(x[j:j+2] in ok for j in range(len(x)-1)): w=v; break
                u.append(w)
            o[k]=u[a0:]
    return o
def rename(U,g,rng):
    """same book, every word swapped for a Voynich word of about the same commonness"""
    C=[w for w,_ in Counter(w for u in U for w in u).most_common()]; V=[w for w,_ in Counter(stock(g)).most_common()]
    j=np.argsort(np.log(np.arange(len(V))+1)+rng.normal(0,.3,len(V))); V=[V[i] for i in j]; V+=[a+b for a,b in zip(V,V[1:]+V[:1])]+[a+b for a,b in zip(V,V[2:]+V[:2])]; V=list(dict.fromkeys(V)); d=dict(zip(C,V)); return [[d[w] for w in u] for u in U]
def deal(g,rng): # Voynich sheets dealt at random to the two sections: no difference on average
    U=[cap(u,GEO[g][2],rng) for u in SH[g]]; U=[U[i] for i in rng.permutation(len(U))]; return U
def swap(U,y,rng,k=12,size=1.5):
    """plant a subject: k middling words become rare in one section and common in the other, in place of other middling words of any spelling"""
    C=Counter(w for u in U for w in u); K=[w for w,n in C.items() if 5<=n<=.012*sum(C.values())]; K=[K[i] for i in rng.permutation(len(K))][:2*k]; ev=dict.fromkeys(K,0); 
    for i,w in enumerate(K): ev[w]=size*(1 if i%2 else -1)
    o=[]
    for u,s in zip(U,y): p=np.exp((1 if s else -1)*np.array([ev.get(w,0) for w in u])/1.); o.append([u[i] for i in rng.choice(len(u),len(u),p=p/p.sum())])
    return o
def pair(p,g,rng):
    L,y=lens(g); a=(y==0).sum()
    if rng.random()<.5 and g=="s2": p=p[::-1]
    f=lambda x:x if isinstance(x,tuple) else (x,0,1)
    return span(f(p[0]),rng,L[:a])+span(f(p[1]),rng,L[a:]),y
def one(k,g,rng):
    L,y=lens(g); return span(ONE[k],rng,L),rng.permutation(y)
def cases(g):
    for k in ONE: yield "N","book "+k,(lambda r,k=k:one(k,g,r))
    yield "N","Voynich sheets dealt at random",(lambda r:(deal(g,r),lens(g)[1]))
    for k in SUBJ: yield "S",k,(lambda r,k=k:pair(SUBJ[k],g,r))
    for k in SUBJ:
        def f(r,k=k): U,y=pair(SUBJ[k],g,r); return rename(U,g,r),y
        yield "S","renamed "+k,f
    for z in(1.,1.8): yield "S",f"planted words {z}",(lambda r,z=z:(lambda U,y:(swap(U,y,r,size=z),y))(deal(g,r),lens(g)[1]))
    for z in(.25,.5,.8):
        def f(r,z=z):
            U=deal(g,r); y=lens(g)[1]; X,F,V,_=prepare(U); return tilt(U,y,F,{w:i for i,w in enumerate(V)},theta(F,V,r,z),r),y
        yield "G",f"tilted Voynich {z}",f
    for z in(.3,.6,1.): 
        yield "G",f"slot {z}",(lambda r,z=z:(slot(g,lens(g)[1],lens(g)[0],r,z),lens(g)[1]))
        yield "G",f"letter {z}",(lambda r,z=z:(letters(g,lens(g)[1],lens(g)[0],r,z),lens(g)[1]))
        yield "G",f"copier {z}",(lambda r,z=z:(copy(g,lens(g)[1],lens(g)[0],r,2*z),lens(g)[1]))
    for z in(300,3000): yield "D",f"copier, own memory {z}",(lambda r,z=z:(longcopy(g,lens(g)[1],lens(g)[0],r,z),lens(g)[1]))
    for k in NAT: yield "G","real spelling "+k,(lambda r,k=k:pair(NAT[k],g,r))
    for k in("herbal","lapidario","lilio","chirino"):
        def f(r,k=k): U,y=one(k,g,r); q=rules(r); return [[q(w) for w in u] if s else u for u,s in zip(U,y)],y
        yield "G","spelling rules "+k,f
    for k in SUBJ:
        def f(r,k=k): U,y=pair(SUBJ[k],g,r); q=rules(r); return [[q(w) for w in u] if s else u for u,s in zip(U,y)],y
        yield "B","subject+rules "+k,f
    for k in list(SUBJ)[:4]:
        def f(r,k=k):
            U,y=pair(SUBJ[k],g,r); U=rename(U,g,r); X,F,V,_=prepare(U); return tilt(U,y,F,{w:i for i,w in enumerate(V)},theta(F,V,r,.6),r),y
        yield "B","renamed+tilt "+k,f
def job(a):
    import zlib
    g,c,n,rep,K=a; r=np.random.default_rng([rep,zlib.crc32((g+n).encode())]); f=[x for x in cases(g) if x[1]==n][0][2]
    try: U,y=f(r); o,z,p=run(U,y,GEO[g][2],r,K=K,draws=2); return dict(g=g,c=c,n=n,rep=rep,o=o.tolist(),z=z.tolist(),p=p.tolist())
    except Exception as e: return dict(g=g,c=c,n=n,rep=rep,err=repr(e))
if __name__=="__main__":
    from multiprocessing import Pool
    reps=[int(x) for x in sys.argv[1].split("-")]; K=int(sys.argv[2]); out=sys.argv[3]; J=[(g,c,n,rep,K) for g in GEO for c,n,_ in cases(g) for rep in range(*reps)]; t=time.time()
    with Pool(11) as P,open(out,"w") as h:
        for i,d in enumerate(P.imap_unordered(job,J)): h.write(json.dumps(d)+"\n"); h.flush()
    print(len(J),"jobs",round(time.time()-t),"s")
