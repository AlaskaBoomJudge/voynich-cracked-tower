"""Star lineup. The lineup was found from spelling (order/voy.txt), so spelling is not an independent witness."""
from base import *
import itertools
from lib import path
g=np.random.default_rng(11); LINE=[105,104,106,107,108,103]; pos=np.arange(6.); PM=np.array(list(itertools.permutations(range(6))))
for src in ("ZL","IT"):
    U,V,raw=build(src); G=np.array([u["g"] for u in U]); lab=np.array([u["L"] for u in U]); ix=[next(i for i,u in enumerate(U) if f in u["fol"]) for f in LINE]; print("=====",src)
    pool=lambda m:sq(sum(np.asarray(U[i]["c"]) for i in np.where(m)[0])); st=G=="3B-stars"; S=np.array([sq(U[i]["c"]) for i in ix])
    E={h:pool(G==h) for h in ("1A-plants","1A-jars","2B-plants","2B-bathing")}; E["all A"]=pool(lab=="A"); E["all B but stars"]=pool((lab=="B")&~st)
    AX={}
    for a in ("1A-plants","1A-jars","all A"):
        for b in ("2B-plants","2B-bathing","all B but stars"): AX[a+" > "+b]=E[b]-E[a]
    for a,b in (("1A-plants","1A-jars"),("2B-plants","2B-bathing")): AX[a+" > "+b]=E[b]-E[a]
    for h in ("1A-plants","1A-jars","2B-plants","2B-bathing"): AX["toward "+h]=E[h]
    X=sq([u["c"] for u in U]); W=X[~st]-X[~st].mean(0); v=np.linalg.svd(W,full_matrices=False)[2][0]; AX["blind line of the other sheets"]=v*np.sign(v@(E["2B-bathing"]-E["1A-plants"]))
    cors=lambda x:((x-x.mean())/np.linalg.norm(x-x.mean()))[PM]@((pos-2.5)/np.linalg.norm(pos-2.5))
    C={k:cors(S@d) for k,d in AX.items()}; mx=np.max([abs(c) for c in C.values()],0); id0=0
    for k,c in C.items(): print(f"  {k:32s} r {c[id0]:+.2f} p {np.mean(abs(c)>=abs(c[id0])-1e-9):.3f}  p with {len(C)} axis choices {np.mean(mx>=abs(c[id0])-1e-9):.3f}")
    ab=[k for k in C if k.split(" > ")[0] in ("1A-plants","1A-jars","all A") and k.split(" > ")[-1] in ("2B-plants","2B-bathing","all B but stars")]; m2=np.max([abs(C[k]) for k in ab],0); k="1A-plants > 2B-bathing"; print("   A-to-B choices only (9): p %.3f for the author's axis"%np.mean(m2>=abs(C[k][0])-1e-9))
    # the lineup is itself the main spelling direction of these sheets
    Y=S-S.mean(0); a,s,vt=np.linalg.svd(Y,full_matrices=False); print("  star sheets' own first direction against lineup |r| %.2f, holds %.2f of their spread"%(abs(r2(Y@vt[0],pos)),s[0]**2/sum(s**2)))
    iso=np.array([abs(r2(Y@d,pos)) for d in g.normal(size=(5000,len(V)))]); inn=np.array([abs(r2(a[:,:5]@(s[:5]*d),pos)) for d in g.normal(size=(5000,5))]); o=np.where(~st)[0]; same=[]
    for _ in range(5000):
        h=g.choice(["A","B"]); j=[i for i in o if lab[i]==h]; x,y=g.choice(j,2,replace=False); same.append(abs(r2(Y@(X[x]-X[y]),pos)))
    r0=abs(C[k][0]); print("  ANY axis against the lineup, chance of r as high as %.2f: random axis %.3f (median r %.2f); two sheets of the same style %.3f (median %.2f)"%(r0,np.mean(iso>=r0),np.median(iso),np.mean(np.array(same)>=r0),np.median(same)))
    # simulated: six star sheets whose spread has no tie to the A-B line; order found by likeness; then test
    d=unit(AX[k]); z=[]; N=[int(U[i]["c"].sum()) for i in ix]
    for _ in range(2000):
        # same likeness structure, random directions: rotate the 5 directions among real spelling directions seen elsewhere
        B=np.linalg.qr((g.normal(size=(5,len(W)))@W).T)[0].T; T=(a[:,:5]*s[:5])@B; e=T-T.mean(0); e=e/np.linalg.norm(e,axis=1,keepdims=True); q=path(e@e.T); z.append(abs(r2((T@d)[q],pos)))
    z=np.array(z); print("  order found from spelling, spread with random directions: median r %.2f, as high as %.2f in %.3f"%(np.median(z),r0,np.mean(z>=r0)))
    q=(S@AX[k]); print("  values",np.round((q-E["1A-plants"]@AX[k])/(AX[k]@AX[k]),2)); 
    from scipy.stats import norm
    print("  without 105/114..., each sheet dropped: r"," ".join(f"{r2(np.delete(q,i),np.delete(pos,i)):+.2f}" for i in range(6)))
    print("== (e) labels 2 and 3")
    H=np.array([u["H"] for u in U]); A0=X[G=="1A-plants"].mean(0); B0=X[G=="2B-bathing"].mean(0); p=(X-A0)@(B0-A0)/((B0-A0)@(B0-A0)); b=lab=="B"; p2,p3=p[b&(H=="2")],p[b&(H=="3")]
    print("  B sheets: label 2",np.sort(p2).round(2),"\n            label 3",np.sort(p3).round(2)); df=p3.mean()-p2.mean(); al=np.r_[p2,p3]; w=[(lambda x:x[:len(p3)].mean()-x[len(p3):].mean())(g.permutation(al)) for _ in range(10000)]; print("  difference of means %+.2f p %.3f; range that chance cannot rule out about +-%.2f; label 3 inside label 2 range %d of %d"%(df,np.mean(np.abs(w)>=abs(df)),2*np.std(w),((p3>=p2.min())&(p3<=p2.max())).sum(),len(p3)))
    def loo(Z,y):
        k=0
        for i in range(len(y)): m=np.arange(len(y))!=i; k+=(np.linalg.norm(Z[i]-Z[m&(y==1)].mean(0))<np.linalg.norm(Z[i]-Z[m&(y==0)].mean(0)))==(y[i]==1)
        return k
    ii=np.where(b&np.isin(H,["2","3"]))[0]; y=(H[ii]=="3")*1; dd=unit(B0-A0); on=(X[ii]@dd)[:,None]; of=X[ii]-np.outer(X[ii]@dd,dd)
    for t,Z in (("place on the line only",on),("everything BUT the line",of)): k=loo(Z,y); print(f"  naming label 2 or 3 from {t}: {k} of {len(y)} right; labels shuffled {np.mean([loo(Z,g.permutation(y)) for _ in range(300)]):.1f}, p {np.mean([loo(Z,g.permutation(y))>=k for _ in range(1000)]):.3f}")
    same=[i for i in ii if U[i]["I"]=="H"]; print("  same pictures (plants):",[(U[i]["fol"],H[i],round(p[i],2)) for i in same])
