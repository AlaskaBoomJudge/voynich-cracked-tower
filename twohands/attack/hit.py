"""Try to break the measured result with own statistics, on own whole-word measures (OWN) and on the original letter measures (LET)."""
import sys,json,csv,math; import numpy as np; from collections import defaultdict,Counter; from scipy.stats import spearmanr,t as tdist; from concurrent.futures import ProcessPoolExecutor
SH=[s for s in json.load(open("oneline/sheets.json")) if "plants" in s["g"]]; K=[s["k"] for s in SH]; Y=np.array([s["g"][0]=="B" for s in SH]); OF={p:i for i,s in enumerate(SH) for p in s["pages"]}; NS=31; BK=np.array([k[0] for k in K]); IA,IB=np.nonzero(~Y)[0],np.nonzero(Y)[0]
D=np.load("twohands/attack/words.npz",allow_pickle=True); pages=sorted(set(D["page"])); PI={p:i for i,p in enumerate(pages)}; PS=np.array([OF[p] for p in pages]); names=list(D["names"])
CP=np.array([PI[p] for p in D["page"]]); CW=D["word"]; M=D["meta"]; dn,up,first,last,line=M[:,2],M[:,3],M[:,4],M[:,5],M[:,6]; CI={(p,int(b)):i for i,(p,b) in enumerate(zip(D["page"],D["box"]))}; dn=np.where(dn>60,np.nan,dn); up=np.where(up>60,np.nan,up)
sp=np.array([np.nanmedian(dn[CP==i]) for i in range(len(pages))]); SS=np.array([np.mean(sp[PS==i]) for i in range(NS)]); ang=json.load(open("human/pen/pages.json"))
cw=Counter(CW); wo=[w for w,_ in cw.most_common()]
def rows(src):
    """-> dict measure: (copy index, key, value)"""
    if src=="OWN": return {n:(np.arange(len(CW)),CW,D["F"][:,j]) for j,n in enumerate(names) if n not in("dark",)}
    g=defaultdict(lambda:([],[],[]))
    for r in csv.DictReader(open("twohands/letters_half.csv",encoding="utf8")):
        i=CI.get((r["page"],int(r["box"])))
        if i is not None: q=g[r["measure"]]; q[0].append(i); q[1].append(r["word"]+r["place"]); q[2].append(float(r["value"]))
    return {m:tuple(map(np.array,v)) for m,v in g.items() if len(set(CP[v[0]]))>90 and m[0] not in "nrskt"}
def clean(src,drop=(),keep=None):
    """each measure: word-and-place mean out (A and B weighted alike through a two-way fit with page), capped, unit = copy spread. -> per copy residual table [copy, measure] (nan = none), mean over the places in a word"""
    out={}
    for m,(i,k,v) in rows(src).items():
        if any(m.startswith(d) for d in drop): continue
        ok=np.isfinite(v)&(True if keep is None else keep[i]); i,k,v=i[ok],k[ok],v[ok]; u,k=np.unique(k,return_inverse=True); md=np.array([np.median(v[k==j]) for j in range(len(u))]); v=v-md[k]; s=1.4826*np.median(abs(v))+1e-9; v=np.clip(v,-3*s,3*s)/s; P=CP[i]; a=np.zeros(len(pages)); c=np.zeros(len(u)); nk=np.maximum(np.bincount(k,minlength=len(u)),1); npg=np.maximum(np.bincount(P,minlength=len(pages)),1)
        for _ in range(30): c=np.bincount(k,v-a[P],minlength=len(u))/nk; a=np.bincount(P,v-c[k],minlength=len(pages))/npg
        r=v-c[k]; n=np.bincount(i,minlength=len(CW)); x=np.bincount(i,r,minlength=len(CW)); out[m]=np.where(n>0,x/np.maximum(n,1),np.nan)
    return list(out),np.column_stack(list(out.values()))
def agg(R,sel,by,n):
    """mean over copies by group"""
    q=np.isfinite(R)&sel[:,None]; o=np.full((n,R.shape[1]),0.); c=np.zeros((n,R.shape[1])); np.add.at(o,by,np.where(q,R,0)); np.add.at(c,by,q); return np.where(c>=2,o/np.maximum(c,1),0)
def pair(R,g,adj=None):
    w=list(g.permutation(wo)); h=np.isin(CW,w[::2]); S=PS[CP]; a,b=agg(R,h,S,NS),agg(R,~h,S,NS); s=np.sqrt(((a-b)**2).mean(0)/2+1e-9); return h,a/s,b/s,s
def loo(a,b,y):
    o=np.zeros(len(y)); 
    for i in range(len(y)): t=np.arange(len(y))!=i; d=a[t&y].mean(0)-a[t&~y].mean(0); d/=np.linalg.norm(d)+1e-9; o[i]=(b[i]-(b[t&y].mean(0)+b[t&~y].mean(0))/2)@d
    return o
auc=lambda x,l:(np.sign(x[l][:,None]-x[~l]).mean()+1)/2
def score(R,y,sub=None,n=10,seed=1,cov=None):
    """style told, sheet left out, judged on other words; mean of n word splits both ways"""
    g=np.random.default_rng(seed); o=0; sub=np.ones(NS,bool) if sub is None else sub
    for _ in range(n):
        h,a,b,s=pair(R,g); a,b=a[sub],b[sub]
        if cov is not None:                       # slopes from within style only
            z=cov[sub]; yy=Y[sub]; c=z-np.where(yy[:,None],z[yy].mean(0),z[~yy].mean(0)); fx=lambda q:q-z@np.linalg.lstsq(c,q-np.where(yy[:,None],q[yy].mean(0),q[~yy].mean(0)),rcond=None)[0]; a,b=fx(a),fx(b)
        o=o+loo(a,b,y)+loo(b,a,y)
    return o/2/n
def anc(x,C,names_):
    """style step with page facts held fixed, ordinary regression over sheets"""
    C=(C-C.mean(0))/C.std(0); X=np.column_stack([np.ones(len(x)),Y,C]); V=np.linalg.inv(X.T@X); b=V@X.T@x; e=x-X@b; df=len(x)-X.shape[1]; se=np.sqrt(np.diag(V)*(e@e)/df); return f"step {b[1]:+.2f} (95% {b[1]-tdist.ppf(.975,df)*se[1]:+.2f} to {b[1]+tdist.ppf(.975,df)*se[1]:+.2f}), p {2*tdist.sf(abs(b[1]/se[1]),df):.3f}"
def wordscore(R,seed=1,n=10):
    """each copy scored on a direction learned from other words and other sheets"""
    g=np.random.default_rng(seed); o=np.zeros(len(CW)); S=PS[CP]
    for _ in range(n):
        h,a,b,s=pair(R,g)
        for tr,use in((a,~h),(b,h)):
            for i in range(NS): t=np.arange(NS)!=i; d=tr[t&Y].mean(0)-tr[t&~Y].mean(0); d/=np.linalg.norm(d); q=use&(S==i); o[q]+=(np.nan_to_num(R[q])/s)@d
    return o/n
def inside(v,x,grp,cl,B=1000,seed=2):
    """slope of v on x with group means out; interval from resampling sheets"""
    ok=np.isfinite(x)&np.isfinite(v); v,x,grp,cl=v[ok],x[ok],grp[ok],cl[ok]; u,k=np.unique(grp,return_inverse=True); n=np.bincount(k); v=v-(np.bincount(k,v)/n)[k]; x=x-(np.bincount(k,x)/n)[k]; xy=np.bincount(cl,x*v,minlength=NS); xx=np.bincount(cl,x*x,minlength=NS); g=np.random.default_rng(seed); c=np.unique(cl); z=[(lambda j:xy[j].sum()/xx[j].sum())(g.choice(c,len(c))) for _ in range(B)]; return xy.sum()/xx.sum(),np.quantile(z,.025),np.quantile(z,.975),x.std(),len(x)
def job(a): R,y,sub,seed=a; return auc(score(R,y,sub,n=3,seed=seed),y)
if __name__=="__main__":
    pr=lambda *a:print(*a,flush=True); S=PS[CP]; ex=ProcessPoolExecutor(5)
    nui=np.array([[np.median(D["F"][S==i,names.index("strokew")]*0+D["F"][S==i,names.index("strokew")]*np.array([dict(zip(D["xhp"],D["xhv"]))[p] for p in D["page"][S==i]])),np.median(D["F"][S==i,-1]),np.mean([dict(zip(D["xhp"],D["xhv"]))[p] for p in pages if OF[p]==i]),np.nanmean([ang[p]["angle"] if p in ang else np.nan for p in pages if OF[p]==i]),np.nanmean([ang[p]["contrast"] if p in ang else np.nan for p in pages if OF[p]==i]),min(SH[i]["fol"])] for i in range(NS)]); NN=["stroke px","darkness","letter size","pen angle","thick/thin","page order"]
    nui=np.where(np.isfinite(nui),nui,np.nanmean(nui,0)); pr("page facts alone, ranking of A/B:",{n:round(max(auc(nui[:,j],Y),1-auc(nui[:,j],Y)),2) for j,n in enumerate(NN)},"line spacing",round(1-auc(SS,Y),2)); pr("sheet spacing A",np.sort(SS[~Y]).round(1),"B",np.sort(SS[Y]).round(1))
    f1=(line==0); mid=(first==0)&(last==0)&(line>0); pr("share of copies first / last in line / first line of page: A",*[round(float(q[~Y[S]].mean()),2) for q in(first,last,f1)],"B",*[round(float(q[Y[S]].mean()),2) for q in(first,last,f1)],"; middle copies A,B",mid[~Y[S]].sum(),mid[Y[S]].sum())
    for src in("OWN","LET"):
        nm,R=clean(src); pr(f"\n===== {src}: {len(nm)} measures:",*nm); X=score(R,Y); g=np.random.default_rng(5); v=auc(X,Y); z=list(ex.map(job,[(R,g.permutation(Y),None,i) for i in range(500)],chunksize=10)); pr(f"style told, sheet and words left out: ranking {v:.2f}, shuffled-sheet p {(1+sum(q>=v for q in z))/501:.3f} (chance 95% {np.quantile(z,.95):.2f}); step {X[Y].mean()-X[~Y].mean():+.2f}; empty gap {X[Y].min()-X[~Y].max():+.2f}")
        pr("  order:",*[f"{K[i]}{'(B)' if Y[i] else ''}{X[i]:+.1f}" for i in np.argsort(X)])
        box=json.load(open("twohands/attack/boxcheck.json")); goodp=np.array([box.get(p,[1])[0]>=.93 and max(map(abs,box.get(p,[1,0,0,0])[2:]))<=1.5 for p in pages])
        var={"box check strong pages only (%d of %d)"%(goodp.sum(),len(pages)):dict(keep=goodp[CP]),"middle of line, not line 1":dict(keep=mid),"line starts and ends only":dict(keep=(first+last>0)),"no stroke-width, fill or direction measures":dict(drop=("strokew","ridge","fill","dir","a_lean","d_lean","l_lean")),"no heights, tails, widths (crop-prone)":dict(drop=("l_","y_t","y_wh","word","ink_high","ink_below","rise","width","crossings","d_tall")),"without f66r f57r":dict(keep=~np.isin(D["page"],["f66r","f57r"]))}
        for k,kw in var.items():
            n2,R2=clean(src,**kw); x=score(R2,Y); pr(f"  {k}: ranking {auc(x,Y):.2f}, B on right side {(x[Y]>0).sum()}/8, A {(x[~Y]<0).sum()}/23")
        g=np.random.default_rng(4); z=[]
        for q in range(12): w=score(clean(src,keep=np.isin(np.arange(len(CW)),np.concatenate([g.choice(np.nonzero(S==i)[0],max(int(mid[S==i].sum()),1),False) for i in range(NS)])))[1],Y,n=3,seed=q); z.append(auc(w,Y))
        pr(f"    same number of copies as 'middle of line', picked at random: {np.median(z):.2f} ({min(z):.2f}-{max(z):.2f})")
        pr("  style step after holding page facts fixed (sheets are the unit):"); pr("    none:",anc(X,np.empty((NS,0)),[]))
        for k,C in {"stroke width":nui[:,[0]],"darkness":nui[:,[1]],"letter size":nui[:,[2]],"pen angle and thick/thin":nui[:,[3,4]],"all but spacing":nui,"line spacing":SS[:,None],"spacing and letter size":np.c_[SS,nui[:,2]]}.items(): pr(f"    {k}:",anc(X,C,0))
        r=spearmanr(SS[~Y],X[~Y]); pr(f"  line spacing against score inside A: rho {r[0]:+.2f} p {r[1]:.4f}; inside B: %+.2f p %.2f"%tuple(spearmanr(SS[Y],X[Y])))
        # two styles made from A only
        yA=np.zeros(NS,bool); yA[IA[np.argsort(SS[IA])[:8]]]=True; vA=auc(score(R,yA[~Y],~Y),yA[~Y]); z=[]
        J=[]; g=np.random.default_rng(6)
        for q in range(400): t=np.zeros(NS,bool); t[g.choice(IA,8,False)]=True; J.append((R,t[~Y],~Y,q))
        z=list(ex.map(job,J,chunksize=10)); pr(f"  scribe-1 sheets only, 8 tightest called 'B': ranking {vA:.2f}, against random picks of 8: p {(1+sum(q>=vA for q in z))/401:.3f} (95% {np.quantile(z,.95):.2f})")
        dA=[];dB=[];g=np.random.default_rng(3); c_=lambda y:[np.dot(p,q)/np.linalg.norm(p)/np.linalg.norm(q) for p,q in y]
        def cosn(ya): 
            g=np.random.default_rng(3); o=[]
            for _ in range(6): h,a,b,s=pair(R,g); lo=np.setdiff1d(IA,IA[ya]); o+= [(a[IA[ya]].mean(0)-a[lo].mean(0),b[Y].mean(0)-b[~Y].mean(0)),(b[IA[ya]].mean(0)-b[lo].mean(0),a[Y].mean(0)-a[~Y].mean(0))]
            return np.mean(c_(o))
        o8=np.argsort(SS[IA])[:8]; v=cosn(o8); z=[cosn(g.choice(23,8,False)) for _ in range(500)]; pr(f"  direction tight A minus loose A against direction B minus A: cosine {v:+.2f}, p {(1+sum(q>=v for q in z))/501:.3f}")
        # does local spacing move letters within one page?
        ws=wordscore(R); step=np.array([ws[S==i].mean() for i in range(NS)]); step=step[Y].mean()-step[~Y].mean(); gapx=SS[Y].mean()-SS[~Y].mean(); loc=np.nanmean(np.c_[dn,up],1); PM=np.array([ws[CP==i].mean() for i in range(len(pages))])
        pr(f"  score per copy: B minus A {step:+.2f}; spacing B minus A {gapx:.1f} px. Slope times that spacing step = part of the B-A step that spacing would give:")
        for k,q in {"inside a page, space below":inside(ws,dn,CP,S),"inside a page, space above":inside(ws,up,CP,S),"inside a page, mean of both":inside(ws,loc,CP,S),"between pages of one sheet":inside(PM,sp,PS,PS),"between A sheets":inside(np.array([ws[S==i].mean() for i in IA]),SS[IA],np.zeros(23,int),IA),"between A pages":inside(PM[~Y[PS]],sp[~Y[PS]],np.zeros((~Y[PS]).sum(),int),PS[~Y[PS]])}.items(): e=[q[0]*gapx,*sorted((q[1]*gapx,q[2]*gapx))]; pr(f"    {k:30s} {e[0]:+.2f} (95% {e[1]:+.2f} to {e[2]:+.2f}) = {100*e[0]/step:.0f}% ({100*e[1]/step:.0f} to {100*e[2]/step:.0f}); spread of spacing {q[3]:.1f} px, n {q[4]}")
        a=~Y[PS]; lo,hi=np.min(sp[a]),np.max(sp[~a]); 
        for w in((lo,hi),(32,36)):
            q=(sp>=w[0])&(sp<=w[1]); qa,qb=q&a,q&~a; g=np.random.default_rng(2); z=[]
            for _ in range(2000):
                c=np.concatenate([g.choice(IA,23),g.choice(IB,8)]); n=np.bincount(c,minlength=NS)[PS]; na,nb=(n*qa).sum(),(n*qb).sum(); na*nb and z.append((n*qb*PM).sum()/nb-(n*qa*PM).sum()/na)
            pr(f"  pages with spacing {w[0]:.0f}-{w[1]:.0f} px in both styles: A {qa.sum()} pages of {len(set(PS[qa]))} sheets, B {qb.sum()} of {len(set(PS[qb]))}; spacing {sp[qa].mean():.1f} and {sp[qb].mean():.1f}; B-A {PM[qb].mean()-PM[qa].mean():+.2f} (95% {np.quantile(z,.025):+.2f} to {np.quantile(z,.975):+.2f}) against {step:+.2f} overall")
