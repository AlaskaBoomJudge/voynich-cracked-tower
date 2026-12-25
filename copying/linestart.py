"""Step 4. His rule that adds a sign at line starts, against the same program choosing an existing word with such a sign."""
from variants import *
ADDS="ydst"
def lsm(text,seed=0):
    """five numbers"""
    f=outside(text,REF,seed); Sh=[[[(t,[S(w) for w in l]) for t,l in p["lines"]] for p in b["pages"]] for b in text]
    ins=[Counter(w for p in b for t,l in p if not t and len(l)>2 for w in l[1:-1]) for b in Sh]; tot=sum(ins,Counter())
    un=[tot[l[0]]-own[l[0]]<=0 for b,own in zip(Sh,ins) for p in b for t,l in p if not t and len(l)>2 and l[0][0] in ADDS and len(l[0])>2]
    # page measure (pagetest/test2.py, second measure): base word on its page, minus the other one-sign neighbours
    PG=[(Counter(w for t,l in p if not t for w in l[1:-1]),[l[0] for t,l in p if not t and len(l)>3]) for b in Sh for p in b]; G=sum((c for c,_ in PG),Counter()); NG=sum(G.values()); signs=[s for s,_ in Counter("".join(G)).most_common(20)]
    def nb(w): return {x for x in {w[:i]+w[i+1:] for i in range(len(w))}|{w[:i]+a+w[i+1:] for i in range(len(w)) for a in signs}|{w[:i]+a+w[i:] for i in range(len(w)+1) for a in signs} if x in G and x!=w and len(x)>1}
    d=[]
    for c,F in PG:
        n=sum(c.values())
        if n<30: continue
        def lift(ws):
            k=sum(c[x] for x in ws); g=(sum(G[x] for x in ws)-k+.5)/(NG-n+50); return math.log2((k+20*g)/(n+20)/g)
        for w in F:
            X=w[1:]
            if w[0] in ADDS and len(X)>1 and G[X]>=5 and G[w]<=.5*G[X]:
                o=nb(w)-{X}
                if o: d.append(lift([X])-lift(o))
    return dict(drop_first=f["drop_first"],second_sign=f["second_sign"],bare_bench=f["bare_bench"],unknown=100*np.mean(un),page=float(np.mean(d)),n_page=len(d),ch_after=f["drop_in"])
h=sheets("home"); tr,te=h[0::2],h[1::2]; ex=T.words_of(tr[:1]); ALL=h[1:]; REF=reference(tr)
def j(a): p,s=a; return lsm(make("scribe",(ex,p,"V",None),ALL,s),s)
if __name__=="__main__":
    K=["drop_first","second_sign","bare_bench","unknown","page"]; nm=dict(drop_first="extra gain when first sign is dropped",second_sign="second sign differs",bare_bench="plain ch, sh fewer",unknown="d, s, y, t first words unknown, %",page="base word raised on its page")
    r=lsm(ALL); o=[lsm(ALL[:i]+ALL[i+1:]) for i in range(len(ALL))]; e={k:se(o,k) for k in K}; best=json.load(open(HERE/"repairs.json"))
    with ProcessPoolExecutor(2) as pool:
        for ti,add in (("his program",{}),("his program, copying from its last words and avoiding the line above",{**best["avoid"],**best["window"]})):
            A,B=[list(pool.map(j,[({**HIS,**add,"prefer":p},60000+1000*p+i) for i in range(100)],chunksize=5)) for p in (0,1)]
            print(f"\n== {ti}; page measure rests on {r['n_page']} words"); 
            for k in K+["ch_after"]:
                a,b=np.array([x[k] for x in A]),np.array([x[k] for x in B]); q=(a[:,None]>b[None]).mean(); ee=e.get(k,0); print(f"{nm.get(k,k):40s} book {r[k]:7.2f} +-{ee:.2f} | added {a.mean():7.2f} ({a.std():.2f}) z {(a.mean()-r[k])/math.hypot(ee,a.std()):+.1f} | existing word {b.mean():7.2f} ({b.std():.2f}) z {(b.mean()-r[k])/math.hypot(ee,b.std()):+.1f} | told apart {100*max(q,1-q):.0f}%")
            M=lambda X:np.array([[x[k] for k in K] for x in X]); a,b=M(A),M(B)
            def fitld(a,b): W=np.linalg.inv((np.cov(a.T)+np.cov(b.T))/2); w=W@(a.mean(0)-b.mean(0)); return w,w@(a.mean(0)+b.mean(0))/2
            w,c=fitld(a[:50],b[:50]); ok=np.mean([*(a[50:]@w>c),*(b[50:]@w<c)]); w,c=fitld(a,b); rv=np.array([r[k] for k in K]); v=rv@w-c; ej=np.array([[x[k] for k in K] for x in o])@w; ee=math.sqrt((len(o)-1)/len(o)*((ej-ej.mean())**2).sum())
            print(f"combined score: right on fresh fakes {100*ok:.0f}%; added texts {(a@w-c).mean():+.1f} ({(a@w).std():.1f}), existing {(b@w-c).mean():+.1f} ({(b@w).std():.1f}), book {v:+.1f} +-{ee:.1f}",flush=True)
