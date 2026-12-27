"""Tests 1 to 3 of PROTOCOL.md on twohands/letters_*.csv. Prints run.txt."""
import csv,json,gzip,math,sys; import numpy as np; from collections import defaultdict,Counter; from itertools import combinations
SH=[s for s in json.load(open("oneline/sheets.json")) if s["g"] in("A-plants","B-plants")]; K=[s["k"] for s in SH]; ST=np.array([s["g"][0]=="B" for s in SH]); LB=np.array([s["H"] for s in SH]); BK=np.array([k[0] for k in K]); OF={p:i for i,s in enumerate(SH) for p in s["pages"]}; NS=len(K); NU=["xh","tilt","sharp","dark","stroke","crowd"]
BX=json.loads(gzip.decompress(open("interruptions/boxes.json.gz","rb").read())); MAP=json.load(open("twohands/maps.json"))
def crowd(p):
    """line step in photo px (small = crowded)"""
    B=np.array([b[1:] for b in BX[p]],float)*MAP[p]["map"][5]; o=[]
    for x,y,w,h in B: q=(B[:,0]<x+w)&(B[:,0]+B[:,2]>x)&(B[:,1]+B[:,3]>y+h+12); o+= [(B[q,1]+B[q,3]).min()-y-h] if q.any() else []
    return np.median(o)
def read(src):
    R=list(csv.DictReader(open(f"twohands/letters_{src}.csv",encoding="utf8"))); n=defaultdict(dict)
    for r in R: n[r["page"]][r["box"]]=[float(r[k]) for k in NU[:5]]
    N={p:np.r_[np.nanmedian(np.array(list(v.values())),0),crowd(p)] for p,v in n.items()}; return R,N
def table(R,N,words,mode="within",nmin=3,drop=(),skip=()):
    """sheet x measure. Two-way fit: value = page + (word,place), so different word mixes do not matter; then nuisances taken out with slopes learned inside sheets"""
    G=defaultdict(lambda: defaultdict(list)); pg=[p for p in N if p not in drop]; ix={p:i for i,p in enumerate(pg)}
    for r in R:
        if r["word"] in words and r["page"] in ix and not (skip and r["measure"].startswith(skip)): G[r["measure"]][r["word"],r["place"]].append((ix[r["page"]],float(r["value"])))
    sh=np.array([OF[p] for p in pg]); Z=np.array([N[p] for p in pg]); Z=(Z-Z.mean(0))/Z.std(0); X={}
    for m,g in G.items():
        P,V,F=[],[],[]
        for f,(k,v) in enumerate(g.items()):
            i,x=np.array(v).T; md=np.median(x); s=1.4826*np.median(abs(x-md)) or x.std() or 1; x=np.clip(x,md-3*s,md+3*s); P+=list(i.astype(int)); V+=list(x); F+=[f]*len(x)
        P,V,F=np.array(P),np.array(V),np.array(F); np_=np.bincount(P,minlength=len(pg)); nf=np.bincount(F); u=np.zeros(len(pg)); c=np.zeros(len(nf))
        for _ in range(60): c=np.bincount(F,V-u[P])/nf; u=np.where(np_>0,np.bincount(P,V-c[F],minlength=len(pg))/np.maximum(np_,1),0)
        w=np_.astype(float); W=np.bincount(sh,w,minlength=NS)
        if mode!="raw":
            me=lambda a: np.bincount(sh,w*a,minlength=NS)/np.maximum(W,1) if mode=="within" else np.full(NS,(w*a).sum()/w.sum()); y=u-me(u)[sh]; D=np.column_stack([z-me(z)[sh] for z in Z.T]); b=np.linalg.solve((D*w[:,None]).T@D+.05*w.sum()*np.eye(6)*np.mean(np.average(D**2,axis=0,weights=w)),(D*w[:,None]).T@y); u=u-Z@b
        res=V-u[P]-c[F]; s=res.std(); X[m]=(np.where(W>=nmin,np.bincount(sh,w*u,minlength=NS)/np.maximum(W,1),np.nan)/s,W)       # unit = spread of single letter copies
    return X
def halves(R,N,A,B,**k):
    a,b=table(R,N,A,**k),table(R,N,B,**k); M=sorted(m for m in a if m in b and np.isfinite(a[m][0]).sum()>=.8*NS and np.isfinite(b[m][0]).sum()>=.8*NS); f=lambda t:np.column_stack([np.where(np.isfinite(t[m][0]),t[m][0]-np.nanmean(t[m][0]),0) for m in M]); Wt=np.column_stack([np.minimum(a[m][1],b[m][1]) for m in M]); return M,f(a),f(b)
def unit(a,b): s=np.sqrt(((a-b)**2).mean(0)/2+1e-6); return a/s,b/s      # every measure in units of its own noise
def lr2(x):
    """2 log(two clumps / one clump), same width"""
    x=(x-x.mean())/x.std(); best=0; n=len(x)
    for q in (.2,.35,.5,.65,.8):
        c=np.quantile(x,q); m=np.array([x[x<=c].mean(),x[x>c].mean()]); p=np.array([q,1-q]); s=.6
        for _ in range(60):
            L=p*np.exp(-(x[:,None]-m)**2/2/s**2)/s; T=L.sum(1)+1e-300; r=L/T[:,None]; k=r.sum(0)+1e-9; m=(r*x[:,None]).sum(0)/k; p=k/n; s=max(math.sqrt((r*(x[:,None]-m)**2).sum()/n),.12)
        L=p*np.exp(-(x[:,None]-m)**2/2/s**2)/s; best=max(best,2*(np.log(L.sum(1)).sum()+n/2))
    return best
def split2(x):
    o=np.sort(x); c=min(((o[:i].var()*i+o[i:].var()*(len(o)-i)),(o[i-1]+o[i])/2) for i in range(3,len(o)-2))[1]; return x>c
def gap(x): o=np.sort(x); g=np.diff(o)[3:-3]; return g.max()/x.std()       # widest empty stretch with at least 4 sheets on each side
def pc(a): v=np.linalg.svd(a-a.mean(0),full_matrices=False)[2][0]; return v
def km(a):
    """direction between the best two clumps on the training half"""
    a=a-a.mean(0); U,S,V=np.linalg.svd(a,full_matrices=False); x=U[:,:5]*S[:5]; best=(1e99,)
    for i,j in combinations(range(0,len(x)),2):
        if (i*7+j)%6: continue
        c=x[[i,j]]
        for _ in range(8):
            l=((x[:,None]-c)**2).sum(2).argmin(1)
            if min(l.sum(),len(l)-l.sum())<3: break
            c=np.array([x[l==0].mean(0),x[l==1].mean(0)])
        else:
            e=((x-c[l])**2).sum()
            if e<best[0]: best=(e,(c[1]-c[0])@V[:5])
    return best[1] if len(best)>1 else pc(a)
def told(a,b,y):
    """direction from the style labels on half a, always without the sheet being scored; score on half b"""
    o=np.zeros(len(y))
    for i in range(len(y)): t=np.arange(len(y))!=i; d=a[t&y].mean(0)-a[t&~y].mean(0); mid=(b[t&y].mean(0)+b[t&~y].mean(0))/2; o[i]=(b[i]-mid)@d/np.linalg.norm(d)
    return o
auc=lambda x,y:(x[y][:,None]>x[~y]).mean()+.5*(x[y][:,None]==x[~y]).mean()
class Book:
    """made-up books with the real sheet-to-sheet spread, real noise and one main direction"""
    def __init__(s,a,b):
        s.n,s.m=a.shape; a=a-a.mean(0); b=b-b.mean(0); C=(a.T@b+b.T@a)/2/(s.n-1); w,V=np.linalg.eigh(C); s.b=V[:,-1]; s.lam=max(w[-1],1e-6); w=np.maximum(w,0); w[-1]=0; s.r=V*np.sqrt(w); s.e=np.sqrt(((a-b)**2).sum(1)/((a-b)**2).sum()*s.n); s.e2=(a-b)/math.sqrt(2)
    def make(s,g,t):
        t=(t-t.mean())/t.std()*math.sqrt(s.lam); S=np.outer(t,s.b)+g.normal(size=(s.n,s.m))@s.r.T; Q=lambda: s.e2[g.integers(0,s.n,s.n)]*g.choice([-1,1],(s.n,1)); return S+Q(),S+Q()
    slide=lambda s,g: g.permutation(np.linspace(0,1,s.n))
    def clumps(s,g,k=8,w=.0): t=np.zeros(s.n); t[:k]=1; return g.permutation(t+w*g.normal(size=s.n))
def test1(a,b,books=1000,seed=1,show=""):
    g=np.random.default_rng(seed); Bk=Book(a,b); D=dict(PC=pc,clump=km); O={}
    f=lambda a,b,d:(lambda x:(lr2(x),gap(x)))(b@d(a)); N={k:np.array([f(*Bk.make(g,Bk.slide(g)),d) for _ in range(books if k=="PC" else books//2)]) for k,d in D.items()}
    for k,d in D.items():
        x=b@d(a); x=x*(1 if auc(x,ST)>=.5 else -1); v=f(a,b,d); s=split2(x); O[k]=dict(lr=v[0],p_lr=(1+(N[k][:,0]>=v[0]).sum())/(1+len(N[k])),gap=v[1],p_gap=(1+(N[k][:,1]>=v[1]).sum())/(1+len(N[k])),same=max((s==ST).mean(),(s!=ST).mean()),auc=auc(x,ST),x=x,s=s,cut=np.quantile(N[k][:,0],.95),N=N[k])
    return O,Bk
def perm(f,y,n=2000,seed=3): g=np.random.default_rng(seed); v=f(y); return v,(1+sum(f(g.permutation(y))>=v for _ in range(n)))/(1+n)
if __name__=="__main__":
    pr=lambda *a,**k:print(*a,flush=True,**k); D={s:read(s) for s in("half","full")}; R,N=D["half"]; cw=Counter(r["word"] for r in {(r["page"],r["box"]):r for r in R}.values()); wo=[w for w,_ in cw.most_common()]; H1,H2=wo[::2],wo[1::2]
    pr("sheets",NS,"A",(~ST).sum(),"B",ST.sum(),"pages",len(N),"word copies",sum(cw.values()),"\nhalf 1:",*H1,"\nhalf 2:",*H2)
    M,a,b=halves(R,N,H1,H2); a,b=unit(a,b); pr(len(M),"measures in both halves:",*M); rel=np.array([np.corrcoef(a[:,j],b[:,j])[0,1] for j in range(len(M))])
    pr("\nNUISANCES by style (page medians) A, B:"); [pr("  ",k,*(round(float(np.mean([N[p][i] for p in N if ST[OF[p]]==t])),2) for t in(False,True))) for i,k in enumerate(NU)]
    ab=(a+b)/2; pr("\nMEASURES: do the halves agree over sheets (r); B minus A over sheet spread, half 1, half 2 (z of difference)")
    for j in np.argsort(-abs(ab[ST].mean(0)-ab[~ST].mean(0))/ab.std(0)): z=[(q[ST,j].mean()-q[~ST,j].mean())/math.sqrt(q[ST,j].var(ddof=1)/ST.sum()+q[~ST,j].var(ddof=1)/(~ST).sum()) for q in(a,b)]; pr(f"   {M[j]:14s} r {rel[j]:+.2f}   {z[0]:+.1f} {z[1]:+.1f}")
    T=table(R,N,wo); pr("   letters found in too few words for both halves, all words together (z of B minus A):",*[f"{m} {(lambda q,y:(q[y].mean()-q[~y].mean())/math.sqrt(q[y].var(ddof=1)/y.sum()+q[~y].var(ddof=1)/(~y).sum()))(t[0][np.isfinite(t[0])],ST[np.isfinite(t[0])]):+.1f} ({int(np.isfinite(t[0]).sum())} sheets);" for m,t in sorted(T.items()) if m not in M and (np.isfinite(t[0])&ST).sum()>4])
    pr("\nTEST 1. style not told; direction from half 1, judged on half 2, and the other way round")
    for nm,(p,q) in dict(half1_to_2=(a,b),half2_to_1=(b,a)).items():
        O,Bk=test1(p,q)
        for k,o in O.items(): pr(f"  {nm} {k:5s}: two-clump score {o['lr']:.1f} (steady slide 95% {o['cut']:.1f}) p {o['p_lr']:.3f}; widest gap {o['gap']:.2f} p {o['p_gap']:.3f}; cut in two agrees with A/B on {round(o['same']*NS)} of {NS} (chance p {perm(lambda y:max((o['s']==y).mean(),(o['s']!=y).mean()),ST)[1]:.3f}); A/B ranking {o['auc']:.2f}"); k=="PC" and pr("     sheets in order:",*[f"{K[i]}{'(B)' if ST[i] else ''}{o['x'][i]:+.1f}" for i in np.argsort(o['x'])])
        g=np.random.default_rng(9)
        for w,t in((0,"two sharp clumps 8/23"),(.15,"two clumps, each 0.15 of the gap wide"),(.3,"0.3 wide")): z=[lr2(y@pc(x)) for x,y in(Bk.make(g,Bk.clumps(g,8,w)) for _ in range(300))]; pr(f"     power if truth is {t}: {np.mean(np.array(z)>=O['PC']['cut']):.2f}")
    pr("  other word splits (30, PC, 300 slide books each):",end=" "); g=np.random.default_rng(11); Q=[]
    for i in range(30):
        w=list(g.permutation(wo)); m,x,y=halves(R,N,w[::2],w[1::2]); x,y=unit(x,y); o=test1(x,y,300,i)[0]["PC"]; Q.append((o["p_lr"],o["p_gap"],o["same"]*NS,o["auc"]))
    Q=np.array(Q); pr("median p clump %.2f, gap %.2f; share under .05: %.2f, %.2f; median agreement %.0f of 31, ranking %.2f"%(*np.median(Q[:,:2],0),*(Q[:,:2]<=.05).mean(0),*np.median(Q[:,2:],0)))
    pr("\n  STYLE TOLD (direction A to B from one half, sheet left out, scored on the other half)")
    def style(a,b,tag,n=1000):
        x=(told(a,b,ST)+told(b,a,ST))/2; v=auc(x,ST); g=np.random.default_rng(4); f=lambda y:auc((told(a,b,y)+told(b,a,y))/2,y); z=np.array([f(g.permutation(ST)) for _ in range(n)]); pr(f"  {tag}: ranking {v:.2f}, chance p {(1+(z>=v).sum())/(1+n):.3f}; right side of the middle: A {(x[~ST]<0).sum()} of {(~ST).sum()}, B {(x[ST]>0).sum()} of {ST.sum()}; middle between A and B {x[ST].min()-x[~ST].max():+.2f} (plus = empty gap)"); return x
    X=style(a,b,"main"); pr("     ",*[f"{K[i]}{'(B'+LB[i]+')' if ST[i] else ''}{X[i]:+.1f}" for i in np.argsort(X)])
    # slide where style is only a cut across it: labels = top 8 along the slide
    def shape(a,b,y): x=(told(a,b,y)+told(b,a,y))/2; return (x[y].mean()-x[~y].mean())/math.sqrt((x[y].var()*y.sum()+x[~y].var()*(~y).sum())/len(y)),x[y].min()-x[~y].max(),lr2(x)
    def cutbook(g,Bk,kind,d):
        t=np.linspace(0,1,NS) if kind=="slide" else np.r_[np.zeros(NS-8),np.ones(8)]; y=np.zeros(NS,bool); y[-8:]=True; m=t[y].mean()-t[~y].mean(); u=(t-t.mean())/m; S=np.outer(u,d)+g.normal(size=(NS,len(d)))@Bk.w.T; Q=lambda:Bk.e2[g.integers(0,NS,NS)]*g.choice([-1,1],(NS,1)); return S+Q(),S+Q(),y
    def toldform(a,b,tag,n=600):
        Bk=Book(a,b); d=(a[ST]+b[ST]).mean(0)/2-(a[~ST]+b[~ST]).mean(0)/2; r=lambda q:np.where(ST[:,None],q-q[ST].mean(0),q-q[~ST].mean(0)); A,B=r(a),r(b); C=(A.T@B+B.T@A)/2/(NS-2); C2=C.copy()
        w,V=np.linalg.eigh(C); u=d/np.linalg.norm(d); wc=np.maximum(w,0); Bk.w=V*np.sqrt(wc); v=shape(a,b,ST); g=np.random.default_rng(6)
        # slide books: spread along d comes from the slide itself, so the extra spread along d is taken out of the rest
        PW=(np.eye(len(u))-np.outer(u,u))@Bk.w; full=Bk.w; Bk.w=PW; s=np.array([shape(*cutbook(g,Bk,"slide",d)) for _ in range(n)]); Bk.w=full; c=np.array([shape(*cutbook(g,Bk,"two",d)) for _ in range(n)]); 
        for i,k in enumerate(("A-B distance over inside spread","empty gap","two-clump score")): pr(f"    {tag} {k}: real {v[i]:.2f}; style = cut across one slide {np.median(s[:,i]):.2f} (95% {np.quantile(s[:,i],.95):.2f}), p {(1+(s[:,i]>=v[i]).sum())/(n+1):.3f}; two clumps {np.median(c[:,i]):.2f} (5% {np.quantile(c[:,i],.05):.2f}), p of being this low {(1+(c[:,i]<=v[i]).sum())/(n+1):.3f}; power {np.mean(c[:,i]>=np.quantile(s[:,i],.95)):.2f}")
    toldform(a,b,"main")
    pr("\n  VARIANTS (style told; then style not told p clump / p gap / agreement)"); V={}
    for tag,(src,kw,ws) in {"no nuisance removed":("half",dict(mode="raw"),wo),"nuisance slopes from all sheets":("half",dict(mode="all"),wo),"full-size photos":("full",{},wo),"without f66r and f57r":("half",dict(drop=("f66r","f57r")),wo),"only words with 30+ copies":("half",{},[w for w in wo if cw[w]>=30]),"without daiin":("half",{},[w for w in wo if w!="daiin"]),"letter bodies only (no tails, heights, widths of l, y, word)":("half",dict(skip=("l_","y_t","y_wh","word")),wo)}.items():
        m,x,y=halves(*D[src],ws[::2],ws[1::2],**kw); x,y=unit(x,y); V[tag]=style(x,y,tag,300); o=test1(x,y,400)[0]["PC"]; pr(f"      not told: {o['p_lr']:.3f} / {o['p_gap']:.3f} / {round(o['same']*NS)} of {NS}, ranking {o['auc']:.2f}, measures {len(m)}")
        if tag=="full-size photos": toldform(x,y,tag,300)
    pr("\nTEST 2. inside style"); d2=lambda p,q,a=a,b=b:float((a[p].mean(0)-a[q].mean(0))@(b[p].mean(0)-b[q].mean(0)))
    I=lambda f:np.nonzero(f)[0]; L2,L3,L5=I(ST&(LB=="2")),I(ST&(LB=="3")),I(ST&(LB=="5")); AA=I(~ST); BB=I(ST); pr("  labels 2:",*[K[i] for i in L2],"| 3:",*[K[i] for i in L3],"| 5:",*[K[i] for i in L5])
    pr(f"  squared distance, noise-free on average: A-B {d2(AA,BB):.1f}; 2-5 {d2(L2,L5):.1f}; 2-3 {d2(L2,L3):.1f}; 5-3 {d2(L5,L3):.1f}; A-2 {d2(AA,L2):.1f}; A-5 {d2(AA,L5):.1f}; A-3 {d2(AA,L3):.1f}")
    al=np.r_[L2,L5]; z=[d2(list(set(al)-set(c)),list(c)) for c in combinations(al,2)]; v=d2(L2,L5); pr(f"  2 against 5: rank {sum(q>=v for q in z)} of {len(z)} ways to pick 2 of these 7 sheets"); z=[d2(list(set(BB)-{i}),[i]) for i in BB]; pr("  each B sheet against the other B sheets:",*[f"{K[i]}{q:.1f}" for i,q in zip(BB,z)]); zA=[d2(list(set(AA)-{i}),[i]) for i in AA]; pr("  each A sheet against the other A sheets:",*[f"{K[i]}{q:.1f}" for i,q in zip(AA,zA)])
    g=np.random.default_rng(8); z=np.array([d2(np.setdiff1d(AA,c)[g.permutation(21)[:5]],c) for c in(g.choice(AA,2,False) for _ in range(2000))]); pr(f"  5 against 2 random A sheets: median {np.median(z):.1f}, 95% {np.quantile(z,.95):.1f}; so 2-5 at {v:.1f} beats {np.mean(z<v):.2f} of them")
    d=((a+b)/2)[ST].mean(0)-((a+b)/2)[~ST].mean(0); pw=[]
    for c in combinations(BB[np.isin(BB,al)],2):
        c=list(c); r=[i for i in al if i not in c]; x,y=a.copy(),b.copy(); x[c]+=np.random.default_rng(sum(c)).permutation(d)*1; y[c]+=np.random.default_rng(sum(c)).permutation(d)*1; f=lambda c:d2([i for i in al if i not in c],list(c),x,y); v0=f(c); pw.append(sum(f(q)>=v0 for q in combinations(al,2))<=1)
    pr(f"  power: a 2-5 difference as large as A-B would rank first in {np.mean(pw):.2f} of tries")
    from scipy.stats import spearmanr,norm
    o=np.arange(NS); 
    for t,f in(("all A sheets",~ST),("booklets 1-7 only",~ST&~np.isin(BK,["O","Q"]))):
        r=spearmanr(o[f],X[f])[0]; q=np.random.default_rng(2); z=[spearmanr(q.permutation(f.sum()),X[f])[0] for _ in range(2000)]; n=f.sum(); pr(f"  A toward B with page order, {t}: rank r {r:+.2f}, one-sided p {(1+sum(v>=r for v in z))/2001:.3f}, n {n}; 80% power needs r {math.tanh((1.645+.84)/math.sqrt(n-3)):.2f}")
    r=spearmanr(o[ST],X[ST])[0]; pr(f"  B sheets, same: {r:+.2f}, n {ST.sum()}")
    pr("\nTEST 3. same booklet (D E F G = booklets 4 to 7)"); mx=np.isin(BK,list("DEFG")); nr=lambda i,J:float(((a[i]-a[J].mean(0))@(b[i]-b[J].mean(0)))); O=[]
    for i in I(mx&~ST): B1=I(ST&(BK==BK[i])); B2=I(ST&mx&(BK!=BK[i])); A1=I(~ST&(BK==BK[i])&(np.arange(NS)!=i)); A2=I(~ST&(BK!=BK[i])); O.append((nr(i,B1),nr(i,B2),nr(i,A1),nr(i,A2))); pr(f"  {K[i]}: to B in its booklet {O[-1][0]:6.1f}, B in the other mixed booklets {O[-1][1]:6.1f}, A in its booklet {O[-1][2]:6.1f}, A elsewhere {O[-1][3]:6.1f}")
    O=np.array(O); pr(f"  nearer to B of its booklet than to A elsewhere: {(O[:,0]<O[:,3]).sum()} of {len(O)}; mean difference {np.mean(O[:,0]-O[:,3]):+.1f}. Single B sheets sit farther out by chance, so next line corrects:")
    # fair version: single sheets only, all pairs
    dd=np.array([[(a[i]-a[j])@(b[i]-b[j]) for j in range(NS)] for i in range(NS)]); same=BK[:,None]==BK; cr=ST[:,None]!=ST; def_=lambda f:dd[f].mean(); m2=mx[:,None]&mx; e=~np.eye(NS,dtype=bool)
    pr(f"  mean single-sheet distance in booklets 4-7: A-B same booklet {def_(m2&same&cr):.1f}, A-B other booklet {def_(m2&~same&cr):.1f}, A-A same {def_(m2&same&~cr&~ST&e):.1f}, A-A other {def_(m2&~same&~cr&~ST):.1f}; A of 4-7 to every A elsewhere {np.mean([dd[i,j] for i in I(mx&~ST) for j in I(~ST) if BK[i]!=BK[j]]):.1f}")
    def bk(q): s=q[:,None]==q; return def_(m2&~s&cr)-def_(m2&s&cr)
    g=np.random.default_rng(7); v=bk(BK); z=[]
    for _ in range(3000):
        q=BK.copy(); 
        for t in(ST,~ST): J=I(mx&t); q[J]=g.permutation(q[J])
        z.append(bk(q))
    pr(f"  A-B pairs nearer inside a booklet by {v:+.1f}, p {(1+sum(t>=v for t in z))/3001:.3f} (95% of shuffles under {np.quantile(z,.95):+.1f}; the A-B step itself is {d2(AA,BB):.1f})")
    y=X; pr(f"  on the A-B line: A sheets in booklets 4-7 {y[mx&~ST].mean():+.2f}, A elsewhere {y[~mx&~ST].mean():+.2f}, B {y[ST].mean():+.2f}; shuffle p {perm(lambda q:y[~ST][q].mean()-y[~ST][~q].mean(),mx[~ST])[1]:.3f}")
