"""counts.py zl | it : plain counts of Kestrel's suspected faults, written here from scratch (no code of the tests). Judged pages against texts written for the same places.
Error of the real pages = leave one sheet out. z = (mean of the texts - real) / that error joined with the spread of single texts."""
import sys,os; from pathlib import Path; MY=Path(__file__).resolve().parent; sys.dont_write_bytecode=True; IT=sys.argv[1]=="it"
if IT: os.environ["VAR"]="it"; sys.path.insert(0,str(MY.parents[1]/"round2/kestrel_attack/pages")); from cfg import *
else: sys.path[:0]=[str(MY.parents[1]/"round2"),str(MY.parents[1])]; from store import *
from detective import one as off1
RS_=list(ROUNDS)[:4] if not IT else list(STD); R3=MY.parent
def texts(i,r):
    if IT: return load(i,r) if i in("kestrel","skribe") else parse((MY/f"texts/it.{i}.{r}.txt").read_text(encoding="utf8"))
    X=get(i,r) if i=="skribe" else parse((ROOT/f"astra_llm/entries/kestrel.{r}.txt" if i=="kestrel" else R3/f"texts/{i}.{r}.txt").read_text(encoding="utf8")); return X[:20]
IDS=["kestrel","skribe"]+(["line2_bat","line3_bat","grille_pub"] if IT else ["line2","line2_pub","line3","grille","grille_pub"])
def raw(b,g):
    """one sheet -> sums (top, bottom) per count, so that sheets can be added and left out"""
    o=defaultdict(lambda:[0.,0.])
    def add(k,a,n): o[k][0]+=a; o[k][1]+=n
    for p in b["pages"]:
        L=[l for _,l in p["lines"]]; W=[w for l in L for w in l]; n=len(W); u=g.permutation(n); SW=[W[i] for i in u]
        for tag,X in (("",W),("~",SW)):          # ~ = the page's own words shuffled
            for lab,D in (("2-5",range(2,6)),("6-20",range(6,21)),("1",(1,))):
                q=[(X[i],X[i+d]) for d in D for i in range(n-d)]; add(tag+"near-copies "+lab,sum(off1(x,y) for x,y in q),len(q)); add(tag+"same word "+lab,sum(x==y for x,y in q),len(q))
            add(tag+"near-copy of one of last 10",sum(any(off1(X[i],X[j]) for j in range(max(0,i-10),i)) for i in range(n)),n)
        c=set(W); add("page words with a near-copy on the page",sum(any(off1(a,b_) for b_ in c) for a in c),len(c))
        # first sign as the line above, inside a paragraph, paragraph tops left out
        G=[];cur=[]
        for ps,l in p["lines"]:
            if ps: G.append(cur); cur=[]
            else: cur.append(l[0][0])
        G.append(cur)
        for x in G:
            m=len(x)
            if m>=2:
                add("same first sign as line above",sum(a==b_ for a,b_ in zip(x,x[1:])),m-1); C=Counter(x); add("~same first sign as line above",sum(v*(v-1) for v in C.values())/(m*(m-1))*(m-1),m-1)   # exact chance if the lines of the paragraph were shuffled
        # lengths, in signs and in letters
        le=np.array([len(w) for w in W],float); mu,va=le.mean(),le.var()
        for l in L:
            z=np.array([len(w) for w in l],float)-mu; k=len(z)
            if k>=2: add("neighbor lengths",float((z[1:]*z[:-1]).sum())/va,k-1); add("lengths two apart",float((z[2:]*z[:-2]).sum())/va,max(0,k-2)); add("line length swing",float(z.sum()**2)/va/k*k/k,1)
        for w in W: add("words with oey",("o","e","y") in set(zip(w,w[1:],w[2:])),1); add("words ending yy",w[-2:]==("y","y"),1)
        # line and the next line, against lines five or more below: share of word pairs one sign apart or equal
        for d,t in ((1,"near"),(5,"far"),(6,"far"),(7,"far"),(8,"far")):
            for a,b_ in zip(L,L[d:]): add("alike, lines "+t,sum(x==y or off1(x,y) for x in a for y in b_),len(a)*len(b_))
    return o
def fin(S):
    t=defaultdict(lambda:[0.,0.])
    for s in S:
        for k,(a,n) in s.items(): t[k][0]+=a; t[k][1]+=n
    v={k:a/n if n else float("nan") for k,(a,n) in t.items()}; o={}
    for k in v:
        if k[0]=="~": continue
        if "~"+k in v: o[k+", %"]=100*v[k]; o[k+", times chance"]=v[k]/v["~"+k] if v["~"+k] else float("nan")
        elif k.startswith("alike"): continue
        elif "length" in k: o[k]=v[k]
        else: o[k+", %"]=100*v[k]
    o["next line alike, times far lines"]=v["alike, lines near"]/v["alike, lines far"]; return o
def job(a):
    i,r=a; g=np.random.default_rng(7)
    if i=="REAL":
        J=halves(*(STD if IT else ROUNDS)[r])[1]; S=[raw(b,g) for b in J]; f=fin(S); n=len(S); d=[fin(S[:k]+S[k+1:]) for k in range(n)]; return a,f,{k:math.sqrt((n-1)/n*sum((x[k]-np.mean([y[k] for y in d]))**2 for x in d)) for k in f}
    X=[fin([raw(b,g) for b in t]) for t in texts(i,r)]; return a,{k:float(np.nanmean([x[k] for x in X])) for k in X[0]},{k:float(np.nanstd([x[k] for x in X],ddof=1)) for k in X[0]}
if __name__=="__main__":
    with ProcessPoolExecutor(4) as p: Q={a:(m,s) for a,m,s in p.map(job,[(i,r) for i in ["REAL"]+IDS for r in RS_])}
    json.dump({f"{i}|{r}":v for (i,r),v in Q.items()},open(MY/f"counts_{sys.argv[1]}.json","w"),indent=1); KS=[k for k in Q["REAL",RS_[0]][0]]
    print("#","IT2a reading, the battle's halves, 12 texts" if IT else "ZL reading, the battle's halves, 20 texts","\nreal value and error, then each program's mean and its z, for A1 A2 B1 B2")
    for k in KS:
        print("\n"+k); f=lambda x:f"{x:7.2f}" if abs(x)<100 else f"{x:7.0f}"; print(f"   {'REAL':11s}"+" ".join(f"{f(Q['REAL',r][0][k])} ({Q['REAL',r][1][k]:.2f})" for r in RS_))
        for i in IDS: print(f"   {i:11s}"+" ".join(f"{f(Q[i,r][0][k])} {(Q[i,r][0][k]-Q['REAL',r][0][k])/max(1e-9,math.hypot(Q['REAL',r][1][k],Q[i,r][1][k])):+5.1f} " for r in RS_))
