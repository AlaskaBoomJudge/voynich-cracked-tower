"""C and D. Exact expectation instead of shuffles: for each pair, chance of likeness if words trade places inside their groups. Errors by resampling pages."""
from cm import *
import glob
def pairex(T,g,a,b):
    """observed minus expected likeness, mean over six variables, per pair"""
    gs,gi=np.unique(g,return_inverse=True); n=np.bincount(gi).astype(float); d=np.zeros(len(a)); ga,gb=gi[a],gi[b]; same=ga==gb
    for f in range(6):
        v=T.F[f][T.t]; C=np.zeros((len(gs),v.max()+1)); np.add.at(C,(gi,v),1); s=(C[ga]*C[gb]).sum(1)/(n[ga]*n[gb]); q=same&(n[ga]>1); s[q]=((C[ga[q]]*(C[ga[q]]-1)).sum(1))/(n[ga[q]]*(n[ga[q]]-1)); s[same&(n[ga]<=1)]=np.nan; d+=(v[a]==v[b])-s
    return 100*d/6
def meta(e,h,N):
    R=[r for x in h for r in voy(e,x)][:N]; pg=np.unique([r[1] for r in R],return_inverse=True)[1]; return dict(pg=pg,li=np.array([r[2] for r in R]),pa=np.array([r[4] for r in R]),kl=np.array([r[5] for r in R]),kr=np.array([r[6] for r in R]))
def ci(d,pg,reps=300,seed=1):
    ok=~np.isnan(d); d=d[ok]; p=pg[ok]; n=pg.max()+1; s=np.bincount(p,d,n); c=np.bincount(p,minlength=n).astype(float); r=np.random.default_rng(seed); w=r.integers(0,n,(reps,n)); m=s[w].sum(1)/np.maximum(c[w].sum(1),1); return d.mean() if len(d) else np.nan,m.std(),m,len(d)
def report(n,L,M):
    T=Tx(L,near=False); I=np.arange(T.n); s=n+"\n"; pg=M["pg"]
    # C: lags 1-10 inside a piece, several kinds of luck
    for mode in("250","100","50","exact","line"):
        g=T.strata(mode); o=[]
        for k in(1,2,3,4,5,6,7,8):
            a=I[:-k][T.ln[:-k]==T.ln[k:]]
            if mode=="line": a=a[(T.pos[a]==1)&(T.pos[a+k]==1)]
            m,sd,_,N=ci(pairex(T,g,a,a+k),pg[a]); o.append(f"{m:5.2f}±{sd:.2f}")
        s+=f"  luck {mode:6s} lag1-8: "+" ".join(o)+"\n"
    # whole lines swapped inside a page: over a written line end, against words at the same places of other lines (2+ lines away) on the page
    st=np.unique(M["li"],return_index=True)[1]; li=np.unique(M["li"],return_inverse=True)[1]; first=st; ln=np.diff(np.r_[st,T.n]); lp=pg[st]; F=T.F[:,T.t]; by=collections.defaultdict(list)
    for i,p in enumerate(lp): by[p].append(i)
    X=[];Y=[]
    for i in range(len(st)-1):
        if lp[i+1]!=lp[i]: continue
        for k in(1,2,3,4):
            for u in range(k):    # a is u from the end, b is k-1-u from the start
                v=k-1-u
                if u>=ln[i] or v>=ln[i+1]: continue
                a=st[i]+ln[i]-1-u; b=st[i+1]+v; o=[st[j]+v for j in by[lp[i]] if abs(j-i-.5)>2 and v<ln[j]]
                if len(o)<3: continue
                fr=100*(F[:,a]==F[:,b]).mean()-100*(F[:,[a]]==F[:,o]).mean(); X.append(fr); Y.append((pg[a],k))
    X=np.array(X); Y=np.array(Y); f=lambda q:"%.2f±%.2f"%ci(X[q],Y[q,0])[:2]
    s+=f"  over a written line end, beyond other lines of the page at the same places: 1 apart {f(Y[:,1]==1)}, 2-4 apart {f(Y[:,1]>1)}\n"
    # D
    g=T.strata("exact"); kl,kr=M["kl"],M["kr"]; LL=kl+kr+1
    def pr(k,q): a=I[:-k]; b=a+k; w=q(a,b); return a[w],b[w]
    same=lambda a,b:T.ln[a]==T.ln[b]; nxt=lambda a,b:(M["li"][b]-M["li"][a]==1)
    K={"inside a line":lambda a,b:same(a,b),
       "inside, both in first 5":lambda a,b:same(a,b)&(kl[b]<5),"inside, both in last 5":lambda a,b:same(a,b)&(kr[a]<5),"inside, middle only":lambda a,b:same(a,b)&(kl[a]>=2)&(kr[b]>=2),
       "their 'line end' (all kinds)":lambda a,b:T.ln[b]-T.ln[a]==1,
       "drawing/unreadable gap, same line":lambda a,b:(M["li"][a]==M["li"][b])&(T.ln[a]!=T.ln[b]),
       "real line end, same paragraph":lambda a,b:nxt(a,b)&(M["pa"][a]==M["pa"][b]),
       "real, same par, both lines 7+ words":lambda a,b:nxt(a,b)&(M["pa"][a]==M["pa"][b])&(LL[a]>=7)&(LL[b]>=7),
       "paragraph end, same page":lambda a,b:nxt(a,b)&(M["pa"][a]!=M["pa"][b])&(pg[a]==pg[b]),"page end":lambda a,b:(pg[a]!=pg[b])}
    B={}
    for name,q in K.items():
        P=[pr(k,q) for k in(2,3,4)]; o=[]; D=[]
        for a,b in P: d=pairex(T,g,a,b); D.append((d,pg[a])); 
        ms=[ci(d,p) for d,p in D]; m=np.nanmean([x[0] for x in ms]); B[name]=(m,np.nanmean([x[2] for x in ms],0)); s+=f"  2-4 apart, {name:38s} {m:5.2f} ± {B[name][1].std():.2f}   pairs {sum(x[3] for x in ms)}\n"
    for nm in("real line end, same paragraph","real, same par, both lines 7+ words"):
        for base in("inside a line","inside, both in first 5","inside, both in last 5"): x=B[nm][1]/B[base][1]; s+=f"    kept: {nm} / {base}: {B[nm][0]/B[base][0]:.2f} (90% range {np.percentile(x,5):.2f} to {np.percentile(x,95):.2f})\n"
    # drop edge words
    for c in(1,2):
        o=[]
        for q in(lambda a,b:same(a,b)&(kl[a]>=c)&(kr[b]>=c),lambda a,b:nxt(a,b)&(M["pa"][a]==M["pa"][b])&(kr[a]>=c)&(kl[b]>=c)):
            ks=range(1+2*c,5+2*c); ms=[ci(pairex(T,g,*pr(k,q)),pg[pr(k,q)[0]]) for k in ks]; o.append((np.nanmean([x[0] for x in ms]),np.nanmean([x[2] for x in ms],0)))
        s+=f"  {c} edge word(s) dropped, {1+2*c}-{4+2*c} apart: inside {o[0][0]:.2f}±{o[0][1].std():.2f}, over a line end in the same paragraph {o[1][0]:.2f}±{o[1][1].std():.2f}\n"
    return s
def job(a):
    n,L,e,h=a; N=sum(map(len,L)); return report(n,L,meta(e,h,N))
if __name__=="__main__":
    from multiprocessing import Pool
    J=[(f"VOYNICH {h} {e}",rd(f"texts4/Voynich_{e}_{h}~0~0.txt"),e,h) for h in("23","1") for e in("ZL","IT")]
    for f in("f_ZL_process_1","f_ZL_process_2","f_ZL_memory_1","f_ZL_memory_2","f_ZL_line_word_1","f_ZL_line_word_2","f_ZL_line_apart_1","f4_ZL_line_state_15_1","f4_ZL_records_1.5_1","f4_ZL_join__1"): J.append((f,pickle.load(open(HERE+f+".pkl","rb")),"ZL","23"))
    with Pool(5) as p:
        for s in p.imap(job,J): print(s,flush=True)
