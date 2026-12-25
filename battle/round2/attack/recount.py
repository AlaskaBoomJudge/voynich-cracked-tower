"""Own recount of the 'no program gets this right' list. Own reader, own sign cutter, own counting; nothing imported from the battle.
Book pages: battle/give/*.learn.txt (the learning file of the swapped match IS the judged half). Fakes: round2/texts (40 each) and attack/w/new (16 fresh each, our wheels and Markelov)."""
import re,sys,random,json; from pathlib import Path; from collections import Counter,defaultdict; import numpy as np
from functools import lru_cache
A=Path(__file__).resolve().parent; R2=A.parent; G=R2.parent/"give"; SG=re.compile(r"\{[^}]*\}|@\d+;|c[tkpf]h|ch|sh|[a-z']"); RS=("A1","A2","B1","B2"); SWAP=dict(A1="A2",A2="A1",B1="B2",B2="B1")
@lru_cache(None)
def cut(w): return tuple(SG.findall(w))
def read(p):
    """-> texts; text = pages; page = [(starts a paragraph, words)]"""
    out=[]
    for r in Path(p).read_text(encoding="utf8").splitlines():
        if r[:1]=="#" or not r.strip(): continue
        if r.startswith("@text"): out.append([])
        elif r.startswith("@page"): out[-1].append([])
        elif r[:2] in("P ","L "): out[-1][-1].append((r[0]=="P",r[2:].replace("."," ").split()))
    return out
@lru_cache(300000)
def like(a,b):
    a,b=cut(a),cut(b); d=list(range(len(b)+1))
    for i,x in enumerate(a,1):
        p,d[0]=d[0],i
        for j,y in enumerate(b,1): p,d[j]=d[j],min(d[j]+1,d[j-1]+1,p+(x!=y))
    return 1-d[-1]/max(len(a),len(b))
def rank(x): x=np.asarray(x,float); u,i,c=np.unique(x,return_inverse=True,return_counts=True); e=np.cumsum(c); return (e-(c-1)/2)[i]
def mi(P):
    n=len(P); xy=Counter(P); x=Counter(a for a,_ in P); y=Counter(b for _,b in P); return sum(v/n*np.log2(v*n/(x[a]*y[b])) for (a,b),v in xy.items())
def count(t,seed=0):
    g=random.Random(seed); o={}; Pw=[l[0] for p in t for s,l in p if s]; Z=[l for p in t for s,l in p if not s]; mid=[w for l in Z for w in l[1:-1]]; L=lambda X:np.mean([len(cut(w)) for w in X]); h=lambda X,f:100*np.mean([f(w) for w in X])
    o["first word of a paragraph / inner words, length in signs"]=L(Pw)/L(mid); o["same, in plain letters"]=np.mean([len(w) for w in Pw])/np.mean([len(w) for w in mid])
    x=[w[1:] if cut(w)[0] in("p","t","k","f") and len(cut(w))>1 else w for w in Pw]; o["same, after taking off a leading p t k f"]=L(x)/L(mid)
    first=[l[0] for l in Z]; o["first word of other lines / inner words"]=L(first)/L(mid)
    s2=[l[1] for l in Z if len(l)>2]; la=[l[-1] for l in Z if len(l)>1]; P=lambda w:"p" in w
    o["last words with p below the top line, %"]=h(la,P); o["inner words with p below the top line, %"]=h(mid,P); o["second words starting sh, %"]=h(s2,lambda w:w[:2]=="sh"); o["inner words starting sh, %"]=h(mid,lambda w:w[:2]=="sh")
    T=lambda w:"t" in cut(w); o["second words with t, %"]=h(s2,T); o["inner words with t, %"]=h(mid,T)
    # words two apart, against pairs from other lines of the same page
    a=[];b=[];n1=[];n5=[]
    for p in t:
        W=[l for _,l in p]
        for i,l in enumerate(W):
            for u,v in zip(l,l[2:]):
                a.append(like(u,v)); q=[m for j,m in enumerate(W) if j!=i]
                if q: b+= [like(u,g.choice(g.choice(q))) for _ in range(2)]
            for d,S in ((1,n1),(5,n5),(6,n5),(7,n5)):
                if i+d<len(W): S.append(np.mean([like(u,v) for u in l for v in W[i+d]]))
    o["words two apart alike, % above same page"]=100*(np.mean(a)/np.mean(b)-1); o["next line alike, % above lines 5 to 7 down"]=100*(np.mean(n1)/np.mean(n5)-1) if n5 else np.nan
    J=[(len(cut(u)),len(cut(v))) for p in t for _,l in p for u,v in zip(l,l[1:])]; x,y=map(rank,zip(*J)); o["long next to long (rank correlation)"]=np.corrcoef(x,y)[0,1]
    # page to page: spread of sign pairs between pages, luck taken off by dealing words over the pages again
    U=[[w for _,l in p for w in l] for p in t]; U=[u for u in U if len(u)>=40]; al=[w for u in U for w in u]
    def spread(U):
        T=[]; 
        for u in U: c=Counter(z for w in u for z in zip(("#",)+cut(w),cut(w)+("#",))); n=sum(c.values()); T.append({k:v/n for k,v in c.items()})
        K=sorted({k for x in T for k in x}); M=np.sqrt(np.array([[x.get(k,0) for k in K] for x in T])); return ((M-M.mean(0))**2).sum(1).mean()
    r=[]
    for _ in range(4): g.shuffle(al); it=iter(al); r.append(spread([[next(it) for _ in u] for u in U]))
    o["change from page to page, above luck x1000"]=1000*(spread(U)-np.mean(r))
    M=[(cut(u)[1:-1],cut(v)[1:-1]) for p in t for _,l in p for u,v in zip(l,l[1:]) if len(cut(u))>2 and len(cut(v))>2]; f=Counter(z for m in M for z in m); M=[tuple(z if f[z]>=20 else "~" for z in m) for m in M]; y=[b for _,b in M]; s=[]
    for _ in range(4): g.shuffle(y); s.append(mi(list(zip([a for a,_ in M],y))))
    o["ties between middles, bits x1000 above luck"]=1000*(mi(M)-np.mean(s))
    c=Counter(al); W=[w for p in t for _,l in p for w in l]; c=Counter(W); o["one-off words, % of different words"]=100*sum(v==1 for v in c.values())/len(c); o["different words per 1000"]=1000*len(c)/len(W)
    return o
SRC={i:R2/f"texts/{n}" for i,n in dict(skribe="skribe_as_published",skribe_refit="skribe_refitted",skribe_noslot="skribe_slots_off",e3="e3_refitted",e3_pub="e3_published",syll="syllable_refitted",syll_pub="syllable_as_published").items()}
OW=("drift","echo","big","stream","markelov","markelov_rep","chain","shuffled"); R11=("skribe","e3","syll")+OW
def file(i,r): return Path(f"{SRC[i]}.{r}.txt") if i in SRC else A/f"w/new/texts/{i}.{r}.txt"
if __name__=="__main__":
    rng=random.Random(1); bk={r:read(G/f"{SWAP[r]}.learn.txt")[0] for r in RS}; B={r:count(bk[r]) for r in RS}; F={}
    for i in list(SRC)+list(OW):
        for r in RS: F[i,r]=[count(t,k) for k,t in enumerate(read(file(i,r))[:16])]
    Bo={r:[count([bk[r][rng.randrange(len(bk[r]))] for _ in bk[r]],k) for k in range(60)] for r in RS}   # pages redrawn
    json.dump(dict(book=B,boot=Bo,fake={f"{i}.{r}":v for (i,r),v in F.items()}),open(A/"recount.json","w"),default=float)
    for k in B["A1"]:
        print("\n"+k); print("   book        "+"  ".join(f"{r} {B[r][k]:7.2f} ({np.nanpercentile([x[k] for x in Bo[r]],2.5):.2f} to {np.nanpercentile([x[k] for x in Bo[r]],97.5):.2f})" for r in RS))
        for i in R11+tuple(x for x in SRC if x not in R11):
            q=[]
            for r in RS:
                v=np.array([x[k] for x in F[i,r]]); q.append(f"{r} {np.nanmean(v):7.2f} ({np.nanmin(v):.2f} to {np.nanmax(v):.2f})")
            print(f"   {i:12s}"+"  ".join(q)+("" if i in R11 else "   not ranked"))
