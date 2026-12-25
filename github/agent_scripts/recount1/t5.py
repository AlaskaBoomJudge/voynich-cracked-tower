# page level of q (before o+gallows), allowing for the previous ending and the gallows: two sides of a leaf against facing pages
from common import *
rng=np.random.default_rng(5)
def lev(V,test,ctx):
    T=collections.defaultdict(lambda:[0,0]); R=[]
    for l in V:
        for a,b in zip(l.words,l.words[1:]):
            if a and b and test(b) is not None: c=ctx(a,b); y=test(b); T[c][0]+=y; T[c][1]+=1; R.append((l.page,l.no,c,y))
    d=collections.defaultdict(list)
    for p,no,c,y in R: d[p].append((no,y-T[c][0]/T[c][1]))
    return d
def leafs(d,mn=8):
    M={p:np.mean([y for _,y in v]) for p,v in d.items() if len(v)>=mn}; k=lambda p:re.match(r"(.*?)([rv])$",p)
    lf=collections.OrderedDict()
    for p in d:
        m=k(p)
        if m and p in M: lf.setdefault(m[1],{})[m[2]]=M[p]
    names=list(lf); full=[n for n in names if len(lf[n])==2]
    fb=np.array([(lf[n]["r"],lf[n]["v"]) for n in full]); num=lambda n:int(re.search(r"\d+",n)[0])
    fc=np.array([(lf[a]["v"],lf[b]["r"]) for a,b in zip(names,names[1:]) if num(b)==num(a)+1 and "v" in lf[a] and "r" in lf[b]])
    return fb,fc
def pt(X,reps=5000):
    if len(X)<5: return None
    o=np.abs(X[:,0]-X[:,1]).mean(); n=np.array([np.abs(X[:,0]-X[rng.permutation(len(X)),1]).mean() for _ in range(reps)]); return o,n.mean(),(n<=o).mean(),len(X)
fm=lambda r:"too few" if r is None else f"{r[0]:.3f} vs {r[1]:.3f} re-paired (p {r[2]:.4f}, {r[3]} pairs)"
q=lambda w:(1 if w[0]=="q" else 0) if re.match(r"q?o[ktKTpfPF]",w) else None
ctx=lambda a,b:(a[-1],b.lstrip("q")[1])
num=lambda p:int(re.search(r"\d+",p)[0])
SEC=(("f75-f84",lambda l:75<=num(l.page)<=84),("f103-f116",lambda l:l.lang=="B" and num(l.page)>=103),("B herbal",lambda l:l.lang=="B" and l.sec=="H"),("all B",lambda l:l.lang=="B"),("A herbal",lambda l:l.lang=="A" and l.sec=="H"))
if __name__=="__main__":
    for nm,f in(("ZL",ZL),("IT",IT)):
        V=voy(f)
        for t,c in SEC:
            d=lev([l for l in V if c(l)],q,ctx); a,b=leafs(d)
            h=[]
            for v in d.values():
                if len(v)>=16: s=sorted(v); k=len(s)//2; h.append((np.mean([y for _,y in s[:k]]),np.mean([y for _,y in s[k:]])))
            h=np.array(h); r=np.corrcoef(h.T)[0,1] if len(h)>4 else float("nan")
            print(f"{nm} {t:10s} two sides {fm(pt(a))} | facing {fm(pt(b))} | top/bottom half of page r={r:+.2f} ({len(h)} pages)",flush=True)
        V2=[l for l in V if 75<=num(l.page)<=84]
        print("   levels f75-84:"," ".join(f"{p}{np.mean([y for _,y in v]):+.2f}" for p,v in lev(V2,q,ctx).items()))
    # general form: initial letters, same test, real books and the manuscript
    print("-- share of each of the 6 commonest first letters; two sides of a leaf, observed/re-paired difference, and p")
    def gen(name,V):
        V=[l for l in V if l.words]; top=[c for c,_ in collections.Counter(w[0] for l in V for w in l.words if w).most_common(6)]; r=[];s=[]
        pgs=list(dict.fromkeys(l.page for l in V)); 
        for c in top:
            d=lev(V,lambda w,c=c:int(w[0]==c),lambda a,b:0); a,b=leafs(d,40); x,y=pt(a,1000),pt(b,1000)
            if x: r.append((x[0]/x[1],x[2]))
            if y: s.append((y[0]/y[1],y[2]))
        if r: print(f"{name:18s} two sides ratio {np.mean([x for x,_ in r]):.2f} p<.05 in {sum(p<.05 for _,p in r)}/{len(r)} | facing ratio {np.mean([x for x,_ in s]) if s else float('nan'):.2f} p<.05 in {sum(p<.05 for _,p in s)}/{len(s)}  ({len(a)} leaves)")
    for nm,f in(("ZL",ZL),("IT",IT)):
        for t,c in SEC: gen(nm+" "+t,[l for l in voy(f) if c(l)])
    for b in BOOKS: gen(b,corema(b))
