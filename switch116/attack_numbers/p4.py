"""what else changes at 30/31, and is the lower part outside the range of star text"""
from base import *
rng=np.random.default_rng(4); P=read(); d=P["f116r"]; L=d["L"]; n=50; W=[w for l in L for w in l]
star=[p for p in P if re.match("f1(0[3-8]|1[1-6])",p) and P[p]["meta"].get("L")=="B"]
def feats(L):
    """name -> (hits per line, base per line)"""
    F={}; nw=np.array([len(l) for l in L],float); S=["".join(l) for l in L]; ns=np.array([len(s) for s in S],float)
    for c in "aoydlrmnsqeikKtTpPfFCSgx": F["sign "+c]=(np.array([s.count(c) for s in S],float),ns)
    for c in "aoydlrsqktpCSTKe": F["start "+c]=(np.array([sum(w[0]==c for w in l) for l in L],float),nw)
    for c in "ydlrmnsoaeg": F["end "+c]=(np.array([sum(w[-1]==c for w in l) for l in L],float),nw)
    for e in("edy","eedy","ey","eey","Cy","Sy","Ky","ky","ty","aiin","ain","ar","al","or","ol","am","dy","an","ody","eol"): F["end -"+e]=(np.array([sum(w.endswith(e) for w in l) for l in L],float),nw)
    for e in("ee","eee","qok","qot","ok","ot","lk","Ce","Se","SK","CK","CT","ke","te","ka","ta","ra","sa","da","Cd","Sd"): F["has "+e]=(np.array([sum(e in w for w in l) for l in L],float),nw)
    for k in(1,2,3,4,5,6,7,8): F["length %s%d"%("" if k<8 else ">=",k)]=(np.array([sum((len(w)==k) if k<8 else len(w)>=8 for w in l) for l in L],float),nw)
    F["repeats next word"]=(np.array([sum(a==b for a,b in zip(l,l[1:])) for l in L],float),nw)
    F["same last sign as word before"]=(np.array([sum(a[-1]==b[-1] for a,b in zip(l,l[1:])) for l in L],float),nw)
    return F
def score(H,N,o,c):
    """signed G of the share above v below; o = orders (S,n)"""
    h=H[o];m=N[o]; a=np.stack([h[:,:c].sum(1),(m-h)[:,:c].sum(1)],-1); b=np.stack([h[:,c:].sum(1),(m-h)[:,c:].sum(1)],-1); s=np.sign(b[:,0]/b.sum(1)-a[:,0]/a.sum(1)); return s*g2(a,b)
F=feats(L); F={k:v for k,v in F.items() if v[0].sum()>=8}; I=np.arange(n)[None]; O=np.array([rng.permutation(n) for _ in range(5000)])
bl=[np.arange(i,min(n,i+5)) for i in range(0,n,5)]; O5=np.array([np.concatenate([bl[j] for j in rng.permutation(10)]) for _ in range(5000)])
# empirical null: the same measure at all cuts with 18+ lines each side on other star and style B pages
E=defaultdict(dict)
for p in star:
    if p=="f116r" or len(P[p]["L"])<36: continue
    f=feats(P[p]["L"]); m=len(P[p]["L"])
    for k in F:
        H,N=f.get(k,(np.zeros(m),np.ones(m))); E[k][p]=max(abs(score(H,N,np.arange(m)[None],c)[0]) for c in range(18,m-17))
R=[]
for k,(H,N) in F.items():
    g=score(H,N,I,30)[0]; q=np.abs(score(H,N,O,30)); q5=np.abs(score(H,N,O5,30)); R.append((k,g,q,q5,(1+(q>=abs(g)-1e-9).sum())/5001,(1+(q5>=abs(g)-1e-9).sum())/5001,np.mean([v>=abs(g) for v in E[k].values()]),H[:30].sum(),N[:30].sum(),H[30:].sum(),N[30:].sum()))
# Westfall-Young on p values (rank based)
def wy(ix,pi):
    Q=np.array([r[ix] for r in R]); rk=np.empty_like(Q); S=Q.shape[1]
    for i in range(len(Q)): s=np.sort(Q[i]); rk[i]=(1+S-np.searchsorted(s,Q[i]-1e-9))/(S+1)
    mn=rk.min(0); return [ (mn<=r[pi]+1e-12).mean() for r in R]
a1,a5=wy(2,4),wy(3,5); print("measures",len(R),"other star pages in the comparison",len(E["sign k"]))
print("p line = lines shuffled; p5 = 5-line blocks shuffled; adj = corrected for all measures; pages = share of other star pages with some mid-page cut as large")
for i in sorted(range(len(R)),key=lambda i:-abs(R[i][1]))[:45]:
    r=R[i]; print(f"  {r[0]:30s} {r[7]:.0f}/{r[8]:.0f}={r[7]/r[8]:.3f} -> {r[9]:.0f}/{r[10]:.0f}={r[9]/r[10]:.3f} G {r[1]:+.1f} p {r[4]:.4f} adj {a1[i]:.3f} | p5 {r[5]:.4f} adj {a5[i]:.3f} | pages {r[6]:.2f}")
print("p<.05 lines:",sum(r[4]<.05 for r in R),"of",len(R),"; adjusted <.05:",[R[i][0] for i in range(len(R)) if a1[i]<.05],"; block adjusted <.05:",[R[i][0] for i in range(len(R)) if a5[i]<.05])
# word length, tokens, vocab with shuffles
def misc(o):
    T=[L[i] for i in o]; a=[w for l in T[:30] for w in l]; b=[w for l in T[30:] for w in l]; m=min(len(a),len(b)); ca,cb=Counter(a),Counter(b)
    return dict(length=np.mean([len(w) for w in b])-np.mean([len(w) for w in a]),types=len(cb),shared_words=sum((ca&cb).values()),max_repeat_below=max(cb.values()),words_per_line=len(b)/20-len(a)/30,adjacent_repeats=sum(x==y for l in T[30:] for x,y in zip(l,l[1:])),new_in_lower=sum(w not in ca for w in b)/len(b))
r0=misc(range(50)); q=[misc(o) for o in O[:3000]]; print("other measures (value, shuffled mean, p two-sided)",{k:(round(float(r0[k]),3),round(float(np.mean([x[k] for x in q])),3),round(float(min(1,2*min(np.mean([x[k]<=r0[k] for x in q]),np.mean([x[k]>=r0[k] for x in q])))),3)) for k in r0})
# words
A=Counter(w for l in L[:30] for w in l);B=Counter(w for l in L[30:] for w in l)
print("single words with G>5:",[(w,A[w],B[w],round(float(g2(np.array([A[w],337-A[w]]),np.array([B[w],216-B[w]]))),1)) for w in set(A)|set(B) if A[w]+B[w]>=5 and g2(np.array([A[w],337.-A[w]]),np.array([B[w],216.-B[w]]))>5])
# rest of the text after the two habits are taken out: letter pairs with k=t, and words ending edy/ey cut to stem
def bag(L,mode):
    c=Counter()
    for l in L:
        for w in l:
            if mode>=1: w=w.replace("t","k").replace("T","K")
            if mode>=2: w=re.sub("e+(dy|y)$","E",w)
            q="^"+w+"$"; c.update(q[i:i+2] for i in range(len(q)-1))
    return c
def hel(a,b): A,B=sum(a.values()),sum(b.values()); return sum((math.sqrt(a[k]/A)-math.sqrt(b[k]/B))**2 for k in set(a)|set(b))
print("whole-text change (letter pairs), z against shuffled lines, best cut with 15+ lines each side; 116r at 30")
for mode,nm in enumerate(("as is","k=t","k=t and -edy=-ey")):
    r=[]
    for p,x in P.items():
        l=x["L"]
        if len(l)<36 or sum(map(len,l))<250: continue
        cs=[30] if 0 else range(15,len(l)-14,3); bl=[bag([y],mode) for y in l]; 
        V={k:i for i,k in enumerate({k for b in bl for k in b})}; X=np.zeros((len(l),len(V))); 
        for i,b in enumerate(bl):
            for k,v in b.items(): X[i,V[k]]=v
        def D(X,cs): c=X.cumsum(0); t=c[-1]; return [((np.sqrt(c[k-1]/c[k-1].sum())-np.sqrt((t-c[k-1])/(t-c[k-1]).sum()))**2).sum() for k in cs]
        def z(cs): v=max(D(X,cs)); q=[max(D(X[rng.permutation(len(l))],cs)) for _ in range(200)]; return (v-np.mean(q))/np.std(q)
        r.append((round(float(z(cs)),1),p))
        if p=="f116r":
            v=D(X,[30])[0]; q=np.array([D(X[rng.permutation(50)],[30])[0] for _ in range(3000)]); me=((v-q.mean())/q.std(),(1+(q>=v).sum())/3001)
    r.sort(reverse=True); print("  ",nm,"116r at 30: z %.1f p %.4f"%me,"rank",[x[1] for x in r].index("f116r")+1,"of",len(r),"top",[(p,s) for s,p in r[:8]],"median z",r[len(r)//2][0])
# nearest pages and range
def vec(L,mode): return bag(L,mode)
U={"UP":L[:30],"LOW":L[30:]}
for p in P:
    if P[p]["meta"].get("L")!="B" or p=="f116r": continue
    l=P[p]["L"]; 
    if len(l)>=20: U.update({p+":%d"%(i+1):l[i:i+20] for i in range(0,len(l)-19,10) if sum(map(len,l[i:i+20]))>=100})
for mode in(0,1,2):
    C={k:bag(v,mode) for k,v in U.items()}; ks=list(U)
    for me in("LOW","UP"):
        s=sorted((hel(C[me],C[k]),k) for k in ks if k!=me); print("nearest 20-line pieces",mode,me,[(k,round(x,3)) for x,k in s[:8]],"other half place",[k for _,k in s].index("UP" if me=="LOW" else "LOW")+1,"of",len(s))
    sk=[k for k in ks if k.split(":")[0] in star]; T=Counter()
    def out(k): 
        T=Counter(); b=k.split(":")[0]
        for j in range(0,1): pass
        for p in star:
            if p!=b and not(p=="f116r"): T.update(bag(P[p]["L"],mode))
        return hel(C[k],T)
    o={k:out(k)*1. for k in sk+["LOW"]}; N={k:sum(C[k].values()) for k in o}; r=sorted(((v*N[k],k) for k,v in o.items()),reverse=True); print("   distance from the rest of the star section (times size), LOW is place",[k for _,k in r].index("LOW")+1,"of",len(r),"pieces; farthest",[(k,round(v,1)) for v,k in r[:6]],"LOW %.1f median %.1f"%(o["LOW"]*N["LOW"],r[len(r)//2][0]))
