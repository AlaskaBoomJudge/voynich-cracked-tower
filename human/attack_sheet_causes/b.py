from core import *
from scipy.stats import spearmanr
sub=lambda k,v=ANG:{p:x for p,x in v.items() if k(p)}
f=lambda k,l=1.25:scal(lambda p:R[p][k][0] if R[p].get(k) and R[p][k][1]>=l else None,True)
print("pages where no word was common enough for the size measure (filled with the mean):",BADW)
print("CLAIM B"); B0=showB("angle",ANG); showB("  front/back average left in",ANG,sideoff=False)
for l in (1.0,1.4,1.5): showB(f"  clear pages >= {l}",scal(lambda p:F[p]["text"][0],True,l))
for h in "123": showB("  label "+h,sub(lambda p:I[p]["H"]==h))
showB("  without f54r's sheet",sub(lambda p:S(p)!=S("f54r"))); showB("  squared differences",ANG,d=lambda a,b:(a-b)**2)
showB("  second ruler (2.3)",scal(lambda p:N2[p][0] if p in N2 and N2[p][1]>=1.25 else None,True)); showB("  one letter mix",f("bal")); showB("  4000 points a page",f("sub")); showB("  no tall signs",f("low",1.15))
FK=scal(lambda p:R[p]["fake"][0],True); showB("  made-up pages, same words",{p:x for p,x in FK.items() if p in ANG})
for n,c in {"photo+parchment out":list(PH.values()),"amount and size out":list(AM.values()),"letter mix out":MX,"all 31 out":list(PH.values())+list(AM.values())+MX}.items(): showB("  "+n,resid(ANG,c)[0])
half=[scal(lambda p:F[p]["half"][i][0] if F[p]["half"][i][0] is not None and F[p]["half"][i][4]>=1.1 else None,True) for i in (0,1)]
showB("  top halves",half[0]); showB("  bottom halves",half[1])
print("\nPHOTO facts by face"); PB={n:showB(n,{p:c(p) for p in ANG}) for n,c in {**PH,**AM}.items()}
print("\nSKIN SIDE. Signed face difference = (1r+2v)/2 - (1v+2r)/2, outer face minus inner face of the folded sheet")
def contr(v,w=(1,-1,-1,1)):
    X=defaultdict(dict); [X[S(p)].update({side(p):x}) for p,x in v.items()]; return {k:sum(a*x[s] for a,s in zip(w,("1r","1v","2r","2v")))/2 for k,x in X.items() if len(x)==4}
c=contr(ANG); v=np.array(list(c.values())); lb={S(p):I[p]["H"] for p in ANG}
for n,q in [("all",v)]+[("label "+h,np.array([x for k,x in c.items() if lb[k]==h])) for h in "123"]: b=[q[g.integers(0,len(q),len(q))].mean() for _ in range(4000)]; print(f"  {n}: mean {q.mean():+.2f} [{np.percentile(b,2.5):+.2f}, {np.percentile(b,97.5):+.2f}], outer steeper in {(q>0).sum()} of {len(q)}, spread {q.std():.2f}")
for n,w in (("face",(1,-1,-1,1)),("leaf",(1,1,-1,-1)),("front/back",(1,-1,1,-1))): q=np.array(list(contr(ANG,w).values())); print(f"  spread of the {n} difference {np.std(q):.2f} (mean {q.mean():+.2f})")
print("  biggest sheets:",[(k[0]+k[1],mid[k],round(x,1)) for k,x in sorted(c.items(),key=lambda t:-abs(t[1]))[:10]])
def alt(c):
    pr=[(c[k],c[(k[0],chr(ord(k[1])+1))]) for k in c if (k[0],chr(ord(k[1])+1)) in c]; a=np.array(pr); return a
for n,cc in [("angle",c)]+[(n,contr({p:q(p) for p in ANG})) for n,q in list(PH.items())]:
    a=alt(cc); m=np.array(list(cc.values())); r=spearmanr(a[:,0],a[:,1]); ks=list(c); rr=spearmanr([c[k] for k in ks],[cc[k] for k in ks]); ra=spearmanr([abs(c[k]) for k in ks],[abs(cc[k]) for k in ks]); print(f"  {n:22s} mean/spread {m.mean()/m.std():+.2f}; neighbor sheets: opposite sign in {(a[:,0]*a[:,1]<0).sum()} of {len(a)}, rank corr {r[0]:+.2f} (p {r[1]:.2f}); with angle face difference {rr[0]:+.2f} (p {rr[1]:.2f}), sizes {ra[0]:+.2f} (p {ra[1]:.2f})")
# touching pages in the bound book: same skin side if like faces like
sm=defaultdict(list); [sm[S(p)].append(x) for p,x in ANG.items()]; e={p:x-np.mean(sm[S(p)]) for p,x in ANG.items() if len(sm[S(p)])==4}; m={s:np.mean([x for p,x in e.items() if side(p)[1]==s]) for s in "rv"}; e={p:x-m[side(p)[1]] for p,x in e.items()}
pr=[(e[f"f{n}v"],e[f"f{n+1}r"]) for n in range(1,117) if f"f{n}v" in e and f"f{n+1}r" in e and S(f"f{n}v")!=S(f"f{n+1}r")]; a=np.array(pr); print(f"  facing pages of different sheets, sheet average taken off: rank corr {spearmanr(a[:,0],a[:,1])[0]:+.2f} (p {spearmanr(a[:,0],a[:,1])[1]:.2f}, {len(a)} openings)")
print("\nPLANTED FACE EFFECT: how often is it seen? sheets keep their averages; page noise 5.5 degrees")
ks=list(c); K=len(ks)
for size in (0,2,4,6):
    hit=0
    for _ in range(200):
        T=[]
        for k in range(K): u=g.normal(0,size/2/.8); x=dict(zip(("1r","1v","2r","2v"),g.normal(0,5.5,4)+u*np.array([1,-1,-1,1]))); T.append([sum(abs(x[a]-x[b]) for a,b in q)/2 for q in PAIR])
        T=np.array(T); o=(T.mean(1)-T[:,0]).mean(); z=(T.mean(1)[None]-T[np.arange(K)[None],g.integers(0,3,(400,K))]).mean(1); hit+=(z>=o).mean()<.05
    print(f"   typical face gap {size} degrees: found {hit/200:.2f}")

print("\nMORE")
for q in (("C","1"),("G","3"),("F","1")): showB(f"  without sheet {q[0]}{q[1]}",sub(lambda p:S(p)!=q))
showB("  without C1, G3, F1",sub(lambda p:S(p) not in (("C","1"),("G","3"),("F","1")))); showB("  without middle sheets",sub(lambda p:mid[S(p)][1]-mid[S(p)][0]>1))
T=B0["T"]; h=np.array([I[f"f{mid[k[0]][0]}r"]["H"] for k in B0["keys"]]); o=T[:,1:].mean(1)-T[:,0]; d=o[h!="2"].mean()-o[h=="2"].mean(); z=[(lambda q:o[q!="2"].mean()-o[q=="2"].mean())(g.permutation(h)) for _ in range(5000)]; print(f"  face advantage, labels 1/3/5 minus label 2: {d:+.2f}, shuffle p {np.mean(np.abs(z)>=abs(d)):.2f}")
a=alt(c); ks=list(c); o=(a[:,0]*a[:,1]).mean(); qs=[k[0] for k in ks]; z=[]
for _ in range(5000):
    n=dict(c)
    for q in set(qs): kk=[k for k in ks if k[0]==q]; [n.__setitem__(k,c[kk[j]]) for k,j in zip(kk,g.permutation(len(kk)))]
    t=alt(n); z.append(((t[:,0]*t[:,1]<0).sum(),(t[:,0]*t[:,1]).mean()))
z=np.array(z); print(f"  alternation of the face difference between neighbor sheets: opposite in {(a[:,0]*a[:,1]<0).sum()} of {len(a)}, by shuffling sheets in the quire {z[:,0].mean():.1f}, p {np.mean(z[:,0]>=(a[:,0]*a[:,1]<0).sum()):.2f}; mean product {o:+.1f}, p {np.mean(z[:,1]<=o):.2f}")
print("  inside quires, face difference by sheet:",{q:[round(c[k],0) for k in sorted(ks) if k[0]==q] for q in sorted(set(qs))})
