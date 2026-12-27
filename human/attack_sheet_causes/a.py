from core import *
from scipy.stats import spearmanr
print("CLAIM A, plain"); a0=showA("angle, words only",ANG)
sub=lambda k:{p:x for p,x in ANG.items() if k(p)}
for h in "123": showA("  label "+h,sub(lambda p:I[p]["H"]==h))
showA("  without middle sheets",sub(lambda p:mid[S(p)][1]-mid[S(p)][0]>1)); showA("  plants, label 1",sub(lambda p:I[p]["H"]=="1" and I[p]["I"]=="H")); showA("  quire+label+subject all the same",sub(lambda p:all(I[q].get("I")==I[p].get("I") for q in I if I[q].get("B") and S(q)==S(p) and re.match(r"f\d+[rv]$",q))))
showA("  second ruler (sheet_survey, 2.3)",scal(lambda p:N2[p][0] if p in N2 and N2[p][1]>=1.25 else None,True)); showA("  left out: f54r",sub(lambda p:p!="f54r"))
for pr in ("rr","vv","rv","vr"):
    showA("  left "+pr[0]+" with right "+pr[1],sub(lambda p:side(p) in ("1"+pr[0],"2"+pr[1])))
k=[p for p in ANG if p in N2]; print("  rulers agree: rank corr %.2f, median gap %.1f"%(spearmanr([ANG[p] for p in k],[gap(N2[p][0],50) for p in k])[0],np.median([abs(gap(N2[p][0],F[p]['text'][0])) for p in k])))
print("\n1. PHOTO AND PARCHMENT facts: do they agree inside sheets, and do they go with angle (rank corr of page values, group means off)?")
def cen(v): m=defaultdict(list); [m[G(p)].append(x) for p,x in v.items()]; return {p:x-np.mean(m[G(p)]) for p,x in v.items()}
cA=cen(ANG)
for n,f in {**PH,**AM}.items(): c=cen({p:f(p) for p in ANG}); r=spearmanr([cA[p] for p in ANG],[c[p] for p in ANG]); showA(f"{n} | with angle {r[0]:+.2f}",{p:f(p) for p in ANG})
print("\n2. ANGLE after taking things out (within-group slopes)")
allc={"photo+parchment (11)":list(PH.values()),"amount and size (5)":list(AM.values()),"letter mix (15)":MX,"photo+amount+mix (31)":list(PH.values())+list(AM.values())+MX}
for n,c in allc.items(): v,r=resid(ANG,c); showA(n+f" R2 {r:.2f}",v)
v,r=resid(ANG,[lambda p:F[p]["dk"],lambda p:np.log(F[p]["text"][1]),lambda p:F[p]["ink"]]); showA(f"ink darkness, thick/thin, stroke width R2 {r:.2f}",v)
print("\n3. TEXT"); f=lambda k,l=1.25:scal(lambda p:R[p][k][0] if R[p].get(k) and R[p][k][1]>=l else None,True)
showA("every page reweighted to one letter mix",f("bal")); showA("4000 stroke points from every page",f("sub")); showA("blobs under 21 px (no tall signs)",f("low",1.15))
FK=scal(lambda p:R[p]["fake"][0],True); FK={p:x for p,x in FK.items() if p in ANG}; showA("made-up pages, same words, other sheets' pen",FK); print("     spread inside groups: real %.2f, made-up %.2f degrees; rank corr %.2f"%(np.std(list(cA.values())),np.std(list(cen(FK).values())),spearmanr([cA[p] for p in ANG],[cen(FK)[p] for p in ANG])[0])); showA("angle minus made-up angle",{p:ANG[p]-FK[p] for p in ANG})
print("\n4. PLACE IN THE QUIRE"); o,W,s,ot=Atest(ANG,ret=True,n=0); L=leaves(ANG); rows=[]
for q in {k[0] for k in L}:
    l=[k for k in L if k[0]==q]
    for i,a in enumerate(l):
        for b in l[i+1:]: rows.append((q,mid[a[1]][int(a[2])-1],mid[b[1]][int(b[2])-1],a[1]==b[1],abs(L[a]-L[b]),a[1],b[1]))
D=lambda r:abs(r[1]-r[2])
for lo,hi in ((1,1),(2,3),(4,5),(6,7),(8,13)):
    x=[r[4] for r in rows if r[3] and lo<=D(r)<=hi]; y=[r[4] for r in rows if not r[3] and lo<=D(r)<=hi]; print(f"  leaves {lo}-{hi} apart: same sheet {np.mean(x) if x else np.nan:.2f} ({len(x)}), other sheets {np.mean(y):.2f} ({len(y)})")
m=[]
for r in rows:
    if r[3]:
        y=[t[4] for t in rows if not t[3] and t[0]==r[0] and abs(D(t)-D(r))<=1]
        if y: m.append(np.mean(y)-r[4])
b=[np.mean(np.array(m)[g.integers(0,len(m),len(m))]) for _ in range(4000)]; print("  same sheet against others in the same group, distance within one: gap %+.2f [%+.2f, %+.2f], %d sheets"%(np.mean(m),*np.percentile(b,[2.5,97.5]),len(m)))
def swap(v,d=dist0):
    L=leaves(v); u=[]
    for q in {k[0] for k in L}:
        sh=sorted({k[1] for k in L if k[0]==q and (q,k[1],"1") in L and (q,k[1],"2") in L})
        for a,b in zip(sh,sh[1:]):
            if ord(b[1])-ord(a[1])==1: A=lambda s,k:L[(q,s,k)]; u.append((d(A(a,"1"),A(b,"2"))+d(A(b,"1"),A(a,"2"))-d(A(a,"1"),A(a,"2"))-d(A(b,"1"),A(b,"2")))/2)
    return np.array(u)
u=swap(ANG); print(f"  swap right leaves of two NEIGHBOR sheets: true pairing better by {u.mean():+.2f} degrees, better in {(u>0).sum()} of {len(u)}; sign-flip p {np.mean([(u*g.choice([-1,1],len(u))).mean()>=u.mean() for _ in range(20000)]):.4f}")
print("\n5. INNER FACE (left back + right front) and OUTER FACE, without middle sheets")
far=lambda p:mid[S(p)][1]-mid[S(p)][0]>1
showA("inner face",sub(lambda p:side(p) in ("1v","2r") and far(p))); showA("outer face",sub(lambda p:side(p) in ("1r","2v") and far(p)))
