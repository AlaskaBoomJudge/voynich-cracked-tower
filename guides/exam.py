import re,random,json,sys
from match2 import *
from multiprocessing import Pool
def lines(W,n=100): return [(i,W[i:i+n]) for i in range(0,len(W),n)]
OT="GEN EXO LEV NUM DEU JOS JDG RUT 1SA 2SA 1KI 2KI 1CH 2CH EZR NEH EST JOB PSA PRO ECC SON ISA JER LAM EZE DAN HOS JOE AMO OBA JON MIC NAH HAB ZEP HAG ZEC MAL".split()
TX=os.path.join(G_,"texts"); NT=["MAT","MAR","LUK","JOH","ACT"]
def bible(l):
    t=open(f"{TX}/bible/{l}.xml",encoding="utf-8",errors="replace").read(); return {m[1]:norm(m[2]) for m in re.finditer(r'''<seg id=["']b\.([A-Z0-9]+\.\d+\.\d+)["'][^>]*>(.*?)</seg>''',t,re.S)}
def books(b,want): 
    out=collections.OrderedDict()
    for k,w in b.items():
        n,c,_=k.split("."); 
        if want(n): out.setdefault(n+c,[]).extend(w)
    return list(out.items())
def P(*g): return [x for q in g for p in sorted(glob.glob(os.path.join(TX,q))) for x in tess(p)]
ISI=lambda:isid(TX+"/isidore17.txt")+isid(TX+"/isidore4.txt")
def pl(): return P("pliny_part.[2347]*.tess","pliny26*.tess")+P("pliny_part.1*.tess")[80:]
def disguise(s,seed,split=0):
    r=random.Random(seed); c=collections.Counter(w for _,x in s for w in x); top={w for w,_ in c.most_common(split)}; key={}; D={}
    def f(w):
        v=(w,r.random()<.5) if w in top else (w,0)
        if v not in D:
            while True:
                n=f"#{r.randrange(10**9)}"
                if n not in key: break
            D[v]=n; key[n]=w
        return D[v]
    o=[(i,[f(w) for w in x]) for i,(_,x) in enumerate(s)]; return o,key
def halves(s,b=1000):
    W=[(i,w) for i,x in s for w in x]; h=[[],[]]
    for j in range(0,len(W),b): h[(j//b)%2].append((j,[w for _,w in W[j:j+b]]))
    return h
def quad(T,G,c): return sum((A*B[np.ix_(c,c)]).sum() for A,B in terms(T,G))
def like(T,X):
    """statistics of text X for the words of T, in T's order"""
    Y=object.__new__(S); Y.__dict__.update(X.__dict__); ix={w:i for i,w in enumerate(X.names)}; p=[ix[w] for w in T.names]; Y.C=[c[np.ix_(p,p)] for c in X.C]; Y.f=X.f[p]; Y.names=T.names; return Y
def solve_all(s,gd,p,ok=None,seed=1,name="",full_=True):
    T=S(s,130); G=S(gd,220); R=full(T,G,p,seed=seed); a=agree(R)[:100].mean(); t=""
    if ok:
        c=R[0][1]; gs=set(G.names); sh=[any(ok(x,g) for g in gs) for x in T.names[:100]]; hit=sum(ok(x,G.names[j]) for x,j in zip(T.names[:100],c)); r=np.random.default_rng(0); ch=np.mean([sum(ok(x,G.names[j]) for x,j in zip(T.names[:100],q)) for q in(np.concatenate([r.permutation(c[k:k+10]) for k in range(0,100,10)]) for _ in range(300))]); h=[sum(ok(x,G.names[j]) for x,j in zip(T.names[:100],q)) for _,q in R]; st=R and np.mean([agree(R)[i]>=.8 for i in range(100)]); sure=[i for i in range(100) if agree(R)[i]>=.99]; t=f"right {hit} of {sum(sh)} ({100*hit/sum(sh):.0f}%), chance {100*ch/sum(sh):.0f}%, all searches {h}; where all five agree {sum(ok(T.names[i],G.names[c[i]]) for i in sure)} of {len(sure)}"
    A,B=halves(s); T1=S(A,130); X=S(B,400); keep=[w for w in T1.names if w in set(X.names)]; R1=full(T1,G,p,seed=seed+50,islands=8); c1=R1[0][1]; idx=[i for i,w in enumerate(T1.names) if w in set(keep)]; T1b=sub(T1,len(T1.names)); T1b.names=keep; Y=like(T1b,X); q=quad(Y,G,c1[idx]); n=sum(c.sum() for c in Y.C); rr=np.random.default_rng(1); q0=[quad(Y,G,c1[idx][np.concatenate([rr.permutation(np.arange(k,min(k+10,len(idx)))) for k in range(0,len(idx),10)])]) for _ in range(20)]
    s_=f"{name}: {sum(len(x) for _,x in s)} words; {t} | no key: agreement {a:.2f}, unseen half {1000*q/n:+.0f} per 1000 pairs (shuffled answers {1000*np.mean(q0)/n:+.0f})"; print(s_,flush=True); return T,G,R
def goldof(lt,lg):
    A,B=bible(lt),bible(lg); V=[k for k in A if k in B]; ca=collections.Counter(); cb=collections.Counter(); j=collections.Counter()
    a0=collections.Counter(w for k in V for w in A[k]); b0=collections.Counter(w for k in V for w in B[k]); ta={w for w,_ in a0.most_common(1500)}; tb={w for w,_ in b0.most_common(1500)}
    for k in V:
        x,y=set(A[k])&ta,set(B[k])&tb; ca.update(x); cb.update(y); j.update((p,q) for p in x for q in y)
    d1=collections.defaultdict(list); d2=collections.defaultdict(list)
    import key; hand={'Italian':key.IT,'German':key.DE}.get(lt,{}); N=len(V)
    for (x,y),n in j.items():
        if x in hand or x in key.DROP.get(lt,[]) or n*N<1.6*ca[x]*cb[y]: continue
        v=2*n/(ca[x]+cb[y]); d1[x].append((v,y)); d2[y].append((v,x))
    g=set()
    for x,l in d1.items(): g|={(x,y) for v,y in sorted(l,reverse=True)[:3] if v>.1}
    for y,l in d2.items(): g|={(x,y) for v,x in sorted(l,reverse=True)[:3] if v>.1}
    return g|{(x,y) for x,l in hand.items() for y in l.split()}
def show(T,G,R,key,n=30): print("     ",", ".join(f"{key[x]}={G.names[j]}" for x,j in zip(T.names[:n],R[0][1])),flush=True)
if __name__=="__main__":
    part=sys.argv[1]
    with Pool(8) as p:
        same=lambda key:(lambda x,g:key[x]==g)
        L1={"Columella":(lambda:P("columella*.tess"),lambda:pl()+P("celsus*.tess")+ISI()),"Celsus":(lambda:P("celsus*.tess"),lambda:pl()+P("columella*.tess")+ISI()),"Livy":(lambda:P("exam/livy*part.1*.tess"),lambda:pl()+P("celsus*.tess")+P("columella*.tess")),"Jerome":(lambda:P("exam/jerome*.tess"),lambda:P("exam/livy*.tess"))}
        if part=="1":
            for n,(t,g) in L1.items(): s,k=disguise(cut(t(),38000),7); T,G,R=solve_all(s,g(),p,same(k),name=n); show(T,G,R,k)
        if part=="2":
            for l in("Latin","Italian","German"):
                go=goldof(l,"Latin") if l!="Latin" else None; s,k=disguise(cut(books(bible(l),lambda b:b in NT),38000),7); gd=books(bible("Latin"),lambda b:b in OT); T,G,R=solve_all(s,gd,p,(lambda x,g:(k[x],g) in go) if go else same(k),name=f"{l} gospels from Latin Old Testament"); show(T,G,R,k)
        if part=="3":
            t,g=L1["Columella"]; t=cut(t(),38000); g=g(); W=[w for _,x in t for w in x]; r=random.Random(3); Z=W[:]; r.shuffle(Z); sys.path.insert(0,os.path.join(G_,"..","alphabets")); import families as F; m=F.mods()
            tests=[("Columella, words shuffled",lines(Z),0),("Columella, 10,000 words",cut(t,10000),0),("Columella, 20,000 words",cut(t,20000),0),("Columella, two spellings for 300 words",t,300)]
            for n,s_,sp in tests: s,k=disguise(s_,7,sp); solve_all(s,g,p,same(k),name=n)
            for i in(1,2): s,k=disguise(lines(m.controls.words(f"data__controls__selfcitation__selfcite_seed{i}.txt")[:38000]),7); solve_all(s,g,p,None,name=f"self-copying made-up Voynich {i}, Latin guide")
            s,k=disguise(lines(m.controls.words("data__controls__naibbe__greshko_nathist_output_ciphertext.txt")[:38000]),7); solve_all(s,g,p,None,name="Naibbe cipher of Latin, Latin guide")
            s,k=disguise(cut(books(bible("German"),lambda b:b in NT),38000),7); solve_all(s,g,p,None,name="German gospels, Latin farming guide")
