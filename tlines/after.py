"""Post hoc: is the whole book more bunched than books, and what is special about t?"""
import sys; sys.argv=["x","none"]; exec(open("tlines/more.py",encoding="utf8").read())
def lt(P): 
    pr=letterpairs(P); return table(P,{a+"/"+b:(a,b) for a,b in pr})
def rel(P,R=1000):
    """single signs: excess co-movement of rates, relative to the sign's own rate squared"""
    c=Counter(ch for p in P for l in p["W"] for w in l for ch in w); N=sum(c.values()); S=[x for x in c if c[x]>=.01*N and x.isalpha()]; T=table(P,None,S); e,z,p,n=excess(P,T,R=R)
    f=np.array([c[s]/N for s in S]); return S,f,e*(1-f)/f,z
def line(nm,P):
    T=lt(P); m=lambda **k:excess(P,T,**k)[0].mean(); S,f,r,z=rel(P,200); print(f"{nm[:44]:44s} mean link by distance 1-5: "+" ".join(f"{m(d=d):+.4f}" for d in range(1,6))+f" | paragraph shuffle {np.nanmean(excess(P,T,R=200,how='par')[0]):+.4f} block {np.nanmean(excess(P,T,R=200,how='block')[0]):+.4f} | single signs: median relative {np.median(r):+.4f} best "+" ".join(f"{S[i]} {r[i]:+.3f}" for i in np.argsort(-r*(z>2))[:4]),flush=True)
S,f,r,z=rel(V); print("Voynich signs, relative bunching:"," ".join(f"{S[i]}({f[i]:.3f}) {r[i]:+.3f} z{z[i]:.1f};" for i in np.argsort(-r)))
line("VOYNICH",V); line("IT2a",it())
for nm,g in [("style "+l,lambda p,l=l:p["L"]==l) for l in "AB"]+[("scribe "+h,lambda p,h=h:p["H"]==h) for h in "123"]+[("plant pages",lambda p:p["I"]=="H"),("star list",lambda p:p["I"]=="S"),("bathing",lambda p:p["I"]=="B")]: line("  "+nm,[p for p in V if g(p)])
def poursigns(w,P):
    o=[];c=0
    for p in P:
        W=[]
        for l in p["W"]:
            n=sum(map(len,l)); q=[]
            while n>0 and c<len(w): q.append(w[c]); n-=len(w[c]); c+=1
            W.append(q)
        if c>=len(w): break
        o.append(dict(p,W=W))
    return o
M=[]
for F in sorted(glob.glob("data/raw/medieval_books/*.txt")):
    if "SOURCE" in F: continue
    w=tok(open(F,encoding="utf8",errors="replace").read())
    if len(w)<30000: continue
    b=os.path.basename(F)[:-4]; P=pour(w,V); line(b,P); Q=poursigns(w,V); x=excess(Q,lt(Q))[0].mean(); print("      cut by sign count:",round(x,4)); M.append(x)
print("cut by sign count, mean of books",np.mean(M),"largest",max(M))
# leftover of t given the other signs of the same line
SS=[s for s in S if s not in "tk"]
def left(P,target,R=2000,how="page"):
    X=[];Y=[]
    for p in P:
        W=p["W"]; n=np.array([max(1,sum(map(len,l))) for l in W],float); a=np.array([[sum(w.count(s) for w in l) for s in SS] for l in W],float)/n[:,None]; c=cnt(W,"t","k"); y=(c[:,0] if target=="t rate" else c[:,1])/n if target!="t/k" else (c[:,0]+0.)/np.maximum(c.sum(1),1)
        b=~p["top"]; a[b]-=a[b].mean(0) if b.any() else 0; y=y.copy(); y[b]-=y[b].mean() if b.any() else 0; a[~b]=0;y[~b]=0; X.append(a);Y.append(y)
    A=np.vstack(X);y=np.concatenate(Y); b=np.linalg.lstsq(A,y,rcond=None)[0]; r2=1-((y-A@b)**2).sum()/(y**2).sum(); s=y.std()
    for tag,g in(("before",0),("after",1)):
        T=[((q-g*(a@b))[:,None],np.full((len(q),1),s)) for a,q in zip(X,Y)]; e,z,p,n=excess(P,T,R=R,how=how); print(f"  {target} ({how}) {tag} the other signs are used (they explain {r2:.2f}): {fmt(e[0],z[0],p[0])}")
for t in("t/k","t rate","k rate"):
    for h in("page","par"): left(V,t,how=h)
