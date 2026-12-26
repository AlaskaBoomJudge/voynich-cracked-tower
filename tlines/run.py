"""Main test, family, reach, copying, by scribe, both readings"""
import sys; sys.path.insert(0,"tlines"); from lib import *
P=zl(); R=2000
def plain(P,how="page",R=2000,words=lambda l:l):
    """share of t among t+k in the next line, after a richer / poorer line than the rest of the page"""
    rng=np.random.default_rng(5); H=np.zeros((R+1,2,2))
    for p in P:
        c=cnt([words(l) for l in p["W"]],"t","k"); b=~p["top"]; i,j=pairs(p)
        if not len(i): continue
        S=c[b].sum(0); o=np.vstack([np.arange(len(c)),perms(p,how,R,rng)]); a=c[o[:,i]]; z=c[o[:,j]]; rest=S-a-z; q=rest[...,0]/np.maximum(rest.sum(-1),1); s=a[...,0]/np.maximum(a.sum(-1),1); ok=(a.sum(-1)>0)&(rest.sum(-1)>0)
        for g,m in enumerate((ok&(s>q),ok&(s<=q))): H[:,g]+=(z*m[...,None]).sum(1)
    x=H[:,:,0]/H.sum(-1); d=x[:,0]-x[:,1]; return x[0],x[1:].mean(0),((d[1:]>=d[0]).sum()+1)/(R+1)
print("lines",sum(len(p["W"]) for p in P),"t",sum(w.count("t") for p in P for l in p["W"] for w in l),"k",sum(w.count("k") for p in P for l in p["W"] for w in l))
T=table(P,CH,SG); names=list(CH)+["sign "+s for s in SG]; nc=len(CH)
D={}
for how in("page","par","block"):
    o,N,n,pp=stat(P,T,how=how,R=R); e,z,p=summ(o,N); D[how]=(o,N); Z=(N-N.mean(0))/N.std(0); mc=np.nanmax(Z[:,:nc],1); ms=np.nanmax(Z[:,nc:],1)
    print(f"\n== shuffle {how}, neighbor pairs {n}; corrected p = largest z of its family (choices {nc}, signs {len(SG)})")
    for q,nm in enumerate(names): print(f"{nm:20s} link {o[q]:+.4f} shuffled {N[:,q].mean():+.4f} | {fmt(e[q],z[q],p[q])} | corrected {((mc if q<nc else ms)>=z[q]).mean():.4f}")
    t,k=nc+SG.index("t"),nc+SG.index("k"); dd=e[t]-e[k]; Nd=(N[:,t]-N[:,t].mean())-(N[:,k]-N[:,k].mean()); print("rate link t minus k",round(dd,4),"p",((Nd>=dd).sum()+1)/(R+1))
print("\nplain words, page shuffle: after richer/poorer",plain(P)); print("paragraph shuffle",plain(P,"par"))
print("\n== reach, t/k (page shuffle)")
Tt=table(P,{"t/k":CH["t/k"]},"tk")
def show(nm,P=P,T=None,**a):
    T=T or table(P,{"t/k":CH["t/k"]},"tk"); o,N,n,_=stat(P,T,**a); e,z,p=summ(o,N); print(f"{nm:34s} pairs {n:5d} | t/k {fmt(e[0],z[0],p[0])} | t rate {fmt(e[1],z[1],p[1])} | k rate {fmt(e[2],z[2],p[2])}",flush=True)
for d in range(1,7): show(f"distance {d}",T=Tt,d=d)
show("distance 5 to 12",T=Tt,dist=range(5,13))
show("over a border, last line + top",T=Tt,kind="cross"); show("top + second line",T=Tt,kind="topnext")
for d in(2,3): show(f"body to body over a border, {d}",T=Tt,kind="crossbody",d=d)
print("\n== parts")
sh=sorted({p["sheet"] for p in P})
parts=[("odd sheets",lambda p:sh.index(p["sheet"])%2==1),("even sheets",lambda p:sh.index(p["sheet"])%2==0)]+[("style "+l,lambda p,l=l:p["L"]==l) for l in "AB"]+[("scribe "+h,lambda p,h=h:p["H"]==h) for h in "12345"]+[("style A scribe 1",lambda p:p["L"]=="A" and p["H"]=="1")]+[("pictures "+i,lambda p,i=i:p["I"]==i) for i in "HSBP"]
for nm,f in parts:
    Q=[p for p in P if f(p)]; show(nm,Q)
    if nm[:5] in("odd s","even ","style"): show("   paragraph shuffle",Q,how="par")
def boot(sel,B=4000):
    _,_,_,pp=stat(P,Tt,R=300); X=np.array([[x[0],y[0],A[0],Bb[0]] for x,y,A,Bb in pp]); g=np.random.default_rng(3); idx=[np.array([i for i,p in enumerate(P) if f(p)]) for f in sel]
    v=lambda i:(lambda s:s[0]/s[1]-s[2]/s[3])(X[i].sum(0)); return [v(i) for i in idx],np.percentile([v(g.choice(idx[0],len(idx[0])))-(v(g.choice(idx[1],len(idx[1]))) if len(idx)>1 else 0) for _ in range(B)],[2.5,97.5])
print("page redraws: all",boot([lambda p:True])); print("scribe 3 minus others",boot([lambda p:p["H"]=="3",lambda p:p["H"]!="3"])); print("style A minus B",boot([lambda p:p["L"]=="A",lambda p:p["L"]=="B"]))
print("\n== breaking tests")
for nm,f in (("each word once per line",lambda l:sorted(set(l))),("first and last word dropped",lambda l:l[1:-1]),("last word dropped",lambda l:l[:-1]),("first word dropped",lambda l:l[1:]),("words with q dropped",lambda l:[w for w in l if "q" not in w]),("only words with q",lambda l:[w for w in l if "q" in w]),("words with ? dropped",lambda l:[w for w in l if "?" not in w])):
    show(nm,T=table(P,{"t/k":CH["t/k"]},"tk",f))
_,_,_,pp=stat(P,Tt,R=200); w=np.array([x[0]-y[0]*A[0]/max(B[0],1e-9) for x,y,A,B in pp]); top=set(np.argsort(-w)[:10]); print("ten pages that carry most:",[P[i]["id"] for i in np.argsort(-w)[:10]]); show("without them (unfair, one-sided)",[p for i,p in enumerate(P) if i not in top]); show("only pages with 2+ paragraphs",[p for p in P if p["par"].max()>0])
# no-position habit: take out line number in paragraph (2,3,4,5,6+), lines left (1,2,3+)
S=defaultdict(lambda:[0,0]); cc=[cnt(p["W"],"t","k") for p in P]
def key(p,i): 
    a=np.where(p["par"]==p["par"][i])[0]; return (p["L"],min(i-a[0],5),min(a[-1]-i,2))
for p,c in zip(P,cc):
    for i in range(len(c)): s=S[key(p,i)]; s[0]+=c[i,0]; s[1]+=c[i].sum()
T2=[]
for p,c,(r,v) in zip(P,cc,Tt):
    ex=np.array([S[key(p,i)][0]/max(1,S[key(p,i)][1]) for i in range(len(c))])*c.sum(1); T2.append(center((c[:,0]-ex)[:,None],c.sum(1)[:,None],p["top"])); T2[-1]=(np.nan_to_num(T2[-1][0]),v[:,:1])
o,N,n,_=stat(P,T2); print("line-place habits taken out",fmt(*[x[0] for x in summ(o,N)]))
print("\n== second reading, IT2a"); Q=it(); show("IT2a page",Q); show("IT2a paragraph",Q,how="par"); print(plain(Q)); ids={p["id"] for p in Q}; show("ZL same pages",[p for p in P if p["id"] in ids])
