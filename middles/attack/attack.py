"""Attack on middles/inflection and on middles/middles.py. Jobs in 4 processes; one line per case to out.txt."""
import os,sys
os.environ["OMP_NUM_THREADS"]=os.environ["OPENBLAS_NUM_THREADS"]="1"
sys.path[:0]=["middles/inflection","pixels"]
from run import *
from voynich import text
def lossy(w,k): # stems blurred: letters before the last two fall into k classes (shape-alike signs); last two signs untouched
    rk={c:i for i,(c,_) in enumerate(Counter("".join(w)).most_common())}
    return ["".join(chr(65+rk[c]%k) for c in x[:-2])+x[-2:] if len(x)>3 else x for x in w]
def clip(w,n): # stems cut short (suspension): at most n signs kept before the last two
    return [x[:-2][:n]+x[-2:] if len(x)>3 else x for x in w]
def shorten(w,L): # join commonest pairs until mean length L
    k=0
    while np.mean([len(x) for x in w])>L and k<60: w=merge(w,3); w=[re.sub("[\ue000-\ue0ff]",lambda m:chr(ord(m[0])+0x100*(k//3+1)),x) for x in w]; k+=3
    return w
def get(c):
    k,sh,nm,x=c
    if k in("ZL","IT","joined"): return text(k,sh)
    if k in("lossy","clip","short"):
        P=shape(sh); w=mid(BOOKS[nm][1](),size(P),.5); return pour(P,dict(lossy=lossy,clip=clip,short=shorten)[k](w,x))
    if k in("jparts","jcopy"): return dict(jparts=f_parts,jcopy=f_copy)[k](text("joined",sh),x)
    return build(c)
def cap(x,k=40):
    t={w:i for i,(w,_) in enumerate(Counter(x).most_common(k))}; return np.array([t.get(w,k) for w in x])
def perm(st,rng): # shuffle inside strata
    o=np.lexsort((rng.random(len(st)),st)); b=np.argsort(st,kind="stable"); q=np.empty(len(st),int); q[b]=o; return q
def mm(T,K=200,seed=1):
    """middle to next middle, edges held. first look: page strata, both words shuffled. one: only the second word's middle moves (keeps middle>next edges).
    block: strata also 6-line block and line place. diff: pairs with equal middles left out as well."""
    rng=np.random.default_rng(seed); M=cap(T.m); B=41; li=np.array([r[-1] for r in T.R]); out={}
    pr=dict(T.pairs); at={(l,p):i for i,(l,p) in enumerate(zip(T.line,T.pos))}; pg=T.page; pr["down"]=np.array([(i,at[l+1,p]) for (l,p),i in at.items() if (l+1,p) in at and pg[at[l+1,p]]==pg[i]])
    ps=idx([f"{p}|{a}|{e}" for p,a,e in zip(pg,T.a,T.e)]); bs=idx([f"{p}|{a}|{e}|{l//6}|{q}" for p,a,e,l,q in zip(pg,T.a,T.e,li,T.place)])
    raw=idx(T.m)
    for nm,st,both in(("first",ps,1),("one",ps,0),("block",bs,0)):
        Q=[perm(st,rng) for _ in range(K)]
        for d in(1,2,3,"down","far"):
            if nm=="first" and d!=1: continue
            i,j=pr[d].T; o=mi(M[i],M[j],B); z=np.array([mi(M[q][i] if both else M[i],M[q][j],B) for q in Q]); same=lambda a,b:((a==b)&(T_ne[i])).mean(); T_ne=np.array([x!="" for x in T.m]); s=same(raw[i],raw[j]); sz=np.array([same(raw[i],raw[q][j]) for q in Q])
            out[f"{nm} {d}"]=(1000*(o-z.mean()),(o-z.mean())/(z.std()+1e-9),100*(s-sz.mean()),(s-sz.mean())/(sz.std()+1e-9))
        if nm!="first":
            i,j=pr[1].T
            def f(m,r): k=r[i]!=r[j]; return mi(M[i][k],m[j][k],B)
            # equal middles dropped in truth and in each shuffle
            def g(q): k=raw[i]!=raw[q][j]; return mi(M[i][k],M[q][j][k],B)
            o=g(np.arange(T.n)); z=np.array([g(q) for q in Q]); out[nm+" unequal"]=(1000*(o-z.mean()),(o-z.mean())/z.std(),0,0)
    return out
def fam(T,which): # other readings of 'stem'
    t=type("t",(),{})()
    if which=="mid-end": t.stem=[f"{h}||{m}" for h,m in zip(T.h,T.m)]; t.e=T.e
    if which=="mid-start": t.stem=[f"{h}||{m}" for h,m in zip(T.h,T.m)]; t.e=T.a
    if which=="mid-both": t.stem=[f"{h}||{m}" for h,m in zip(T.h,T.m)]; t.e=[a+"-"+e for a,e in zip(T.a,T.e)]
    if which=="start-of-rest": t.stem=[f"{h}||{(m+e)[::-1]}" for h,m,e in zip(T.h,T.m,T.e)]; t.e=T.a # tail then = signs next to the start
    b=testB(t,sims=120,tail=1 if which!="start-of-rest" else 2); return b["score"],b["z"]
def subj(T,seed=0,K=20): # subject news of endings that is not just inherited from the stem: swap endings inside a stem over the whole scribe
    S=testS(T,sims=300)
    if not S: return None
    rng=np.random.default_rng(seed); st=idx(T.stem); e=T.e; E=np.array(e,dtype=object); q=[]; hs=[(T.h[T.page==p][0],T.sec[T.page==p][0]) if (T.page==p).any() else ("","") for p in range(T.page.max()+1)]
    for _ in range(K): T.e=tuple(E[perm(st,rng)]); q.append(testS(T,sims=2)["ending"][0])
    T.e=e; return dict(obs=1000*S["ending"][0],z=S["ending"][1],inherited=1000*np.mean(q),sd=1000*np.std(q))
def do(j):
    what,c,r=j
    try:
        P=get(c); T=Tok(P,r); s=f"{what:5s} {r:7s} {' '.join(map(str,c))[:44]:44s} n={T.n} "
        if what=="mm": s+=" ; ".join(f"{k}: {v[0]:.0f}mb z{v[1]:.1f} same{v[2]:+.1f}% z{v[3]:.1f}" for k,v in mm(T).items())
        if what=="fam": s+=" ; ".join(f"{k} {a:.2f} z{b:.1f}" for k in("mid-end","mid-start","mid-both","start-of-rest") for a,b in[fam(T,k)])
        if what=="B": 
            b=testB(T); s+=f"stem families {b['score']:.2f} z{b['z']:.1f} multi {b['multi']} pairs {b['pairs']} kinds of middles {len(set(T.m))} endings {len(set(T.e))} mean word length {np.mean([len(w) for w in T.w]):.2f}"
        if what=="A":
            a=testA(T,seed=7); s+="unlike d1 %.1f same d1..3 %.1f %.1f %.1f"%(a[1]["unlike"],a[1]["same"],a[2]["same"],a[3]["same"])
        if what=="S": s+=str({k:round(float(v),1) for k,v in subj(T).items()})
    except Exception as e: s=f"{j} ERROR {e!r}"
    return s
if __name__=="__main__":
    V=[("ZL",s,"-",0) for s in("s1","s2","s3")]; F=[(k,s,"Voynich",i) for k in("parts","copy","chain") for s in("s2","s3") for i in(1,2,4)]+[("selfcite","s2","-",i) for i in(1,2,3)]
    BK=[("book","s2",b,.15) for b in("Latin herbal","Latin Scot astrology","Latin Bacon","Latin Pliny","Latin Celsus","Latin Vulgate gospels","Italian Crescenzi","Castilian Lilio","German gospels","English gospels","Finnish gospels","Turkish gospels","Latin as written, abbreviated (Vienna 4135)")]
    J=[]
    if "mm" in sys.argv: J+=[("mm",c,"blunt") for c in V+F+BK+[("short","s2",b,4.6) for b in("Latin herbal","Latin Pliny","Italian Crescenzi","Castilian Lilio","English gospels")]]+[("mm",c,"learned") for c in V]
    if "fam" in sys.argv: J+=[("fam",c,"blunt") for c in V+F+BK]+[("fam",c,"learned") for c in V+F[:12]+BK]
    if "B" in sys.argv: J+=[("B",(k,"s2",b,x),r) for b in("Latin herbal","Latin Pliny","Latin Bacon") for k,x in(("lossy",12),("lossy",6),("lossy",3),("clip",3),("clip",2),("clip",1),("short",4.6),("short",4.0)) for r in("blunt","learned")]+[("B",c,"blunt") for c in V]
    if "A" in sys.argv: J+=[("A",(k,"s2","-",0),"blunt") for k in("ZL","IT","joined")]+[("A",(k,"s2","-",i),"blunt") for k in("jparts","jcopy") for i in range(1,9)]
    if "S" in sys.argv: J+=[("S",c,r) for c in[("ZL","s2","-",0),("two","s2","Latin",0),("two","s2","Italian",0),("two","s2","Finnish",0)] for r in("blunt","learned")]
    with Pool(4) as p, open("middles/attack/out.txt","a",encoding="utf8") as g:
        for s in p.imap(do,J): print(s,flush=True); g.write(s+"\n"); g.flush()
