"""Attack 4 and 5."""
from core import *
import io,contextlib
with contextlib.redirect_stdout(io.StringIO()):
    import between as N; import halfway as HW
W,X,P,vec,M,H1,H2,pl=N.W,N.X,N.P,N.vec,N.M,N.H1,N.H2,N.pl; PL=H1+H2; y=np.array([0]*len(H1)+[1]*len(H2))
print("sheets label 1 plants",len({sheet(p) for p in H1}),"label 2 plants",len({sheet(p) for p in H2}))
v=np.array([P[p] for p in PL]); print("plant pages, their axis: strictly between .25 and .75:",[(p,INFO[p],round(P[p],2)) for p in PL if .25<P[p]<.75])
def at2(x,a,b): d=b-a; return float((x-a)@d/(d@d))
def heldsheet(XX): 
    o={}
    for p in PL: a=np.mean([XX[q] for q in H1 if sheet(q)!=sheet(p)],0); b=np.mean([XX[q] for q in H2 if sheet(q)!=sheet(p)],0); o[p]=at2(XX[p],a,b)
    return o
def desc(o,t): a=np.sort([o[p] for p in H1]); b=np.sort([o[p] for p in H2]); m=sum(.25<z<.75 for z in o.values()); c=sum(.35<z<.65 for z in o.values()); print(f"{t:46s} label1 top {np.round(a[-4:],2)} label2 low {np.round(b[:3],2)} in .25-.75: {m}, in .35-.65: {c}",flush=True)
desc(heldsheet(X),"their pairs, real sheets held out")
# no edy: drop every word with 'ed'
def mk(ws,f): 
    c=Counter(z for w in ws for z in f(w)); n=sum(c.values()) or 1; return {k:math.sqrt(q/n) for k,q in c.items()}
def space(f,WW=W): V={p:mk(WW[p],f) for p in PL}; K=sorted({k for q in V.values() for k in q}); return {p:np.array([V[p].get(k,0) for k in K]) for p in PL}
pairs=lambda w:zip(("#",)+w,w+("#",)); noed={p:[w for w in W[p] if ("e","d") not in list(zip(w,w[1:]))] for p in PL}
desc(heldsheet(space(pairs,noed)),"all words with 'ed' removed"); desc(heldsheet(space(lambda w:w)),"single signs only")
# without labels
def pc(XX,only=None):
    A=np.array([XX[p] for p in (only or PL)]); A=A-A.mean(0); U,s,Vt=np.linalg.svd(A,full_matrices=False); return U[:,0]*s[0],s**2/(s**2).sum(),Vt[0]
def loo(XX):
    """first direction of spread learned without the page's sheet, no labels; sign fixed by the full-fit direction"""
    _,_,r=pc(XX); o=[]
    for p in PL:
        q=[z for z in PL if sheet(z)!=sheet(p)]; m=np.mean([XX[z] for z in q],0); d=pc(XX,q)[2]; d=d*np.sign(d@r); o.append((XX[p]-m)@d)
    return np.array(o)
def two(z):
    """best cut: returns cut share, spread explained, and Ashman-like gap"""
    s=np.sort(z); b=max(range(5,len(s)-4),key=lambda k:k*(len(s)-k)*(s[:k].mean()-s[k:].mean())**2); return b,abs(s[:b].mean()-s[b:].mean())/math.sqrt((s[:b].var()+s[b:].var())/2),s
def mid(z):
    b,g,s=two(z); a,c=s[:b].mean(),s[b:].mean(); q=(z-a)/(c-a); return b,g,q
for t,XX in (("pairs",X),("pairs, no 'ed' words",space(pairs,noed)),("signs",space(lambda w:w))):
    z,share,_=pc({p:XX[p] for p in PL}); z=loo(XX); z=z*np.sign(np.corrcoef(z,y)[0,1]); b,g,q=mid(z); cl=q>.5
    print(f"NO LABELS, {t}: first direction holds {100*share[0]:.0f}% (second {100*share[1]:.0f}%); groups {int((~cl).sum())}/{int(cl.sum())}; pages placed against label {[(PL[i],round(q[i],2)) for i in np.where(cl!=(y==1))[0]]}; middle .25-.75: {[(PL[i],round(q[i],2)) for i in np.where((q>.25)&(q<.75))[0]]}; separation {g:.1f}",flush=True)
# what drift would look like: every page a mix, share t; order never matters
rng=np.random.default_rng(1); a=[w for p in H1 for w in W[p]]; bb=[w for p in H2 for w in W[p]]; nn=[len(W[p]) for p in PL]; obs25=sum(.25<z<.75 for z in v)
real,ex=[],None
def world(ts):
    XX=[M(vec([ (bb[rng.integers(len(bb))] if rng.random()<t else a[rng.integers(len(a))]) for _ in range(n)])) for t,n in zip(ts,nn)]
    XX=np.array(XX); o=np.argsort(ts); lab=np.zeros(len(ts),int); lab[o[-len(H2):]]=1   # labels cut the drift where the real counts cut it
    A,B=XX[lab==0],XX[lab==1]; sA,sB=A.sum(0),B.sum(0); q=[]
    for i,x in enumerate(XX): a_=(sA-x*(lab[i]==0))/(len(A)-(lab[i]==0)); b_=(sB-x*(lab[i]==1))/(len(B)-(lab[i]==1)); q.append(at2(x,a_,b_))
    q=np.array(q); return sum((q>.25)&(q<.75)),sum((q>.35)&(q<.65))
n=len(PL); print(f"\nreal plant pages: {obs25} of {n} in .25-.75, {sum(.35<z<.65 for z in v)} in .35-.65")
def rep(t,f): r=np.array([world(f()) for _ in range(40)]); print(f"  {t:60s} in .25-.75: {r[:,0].mean():.1f} [{np.percentile(r[:,0],2.5):.0f},{np.percentile(r[:,0],97.5):.0f}]  in .35-.65: {r[:,1].mean():.1f}  share of worlds with as few as real: {np.mean(r[:,0]<=obs25):.2f}",flush=True)
rep("steady drift from first page to last",lambda:np.linspace(0,1,n))
cut=1-len(H2)/n
for w in(.5,.3,.2,.1,.05): rep(f"level, then drift over {int(100*w)}% of the plant pages, then level",lambda:np.clip((np.linspace(0,1,n)-cut+w/2)/w,0,1))
rep("drift, no plant pages made in the middle half of it",lambda:np.r_[np.linspace(0,.25,len(H1)),np.linspace(.75,1,len(H2))])
rep("two flat styles",lambda:np.r_[np.zeros(len(H1)),np.ones(len(H2))])
f=lambda ps:100*np.mean([.25<P[p]<.75 for p in ps]); print("share of plant pages in the middle half: %.1f%% [%.1f, %.1f]"%(f(PL),*ci(boot(PL,f))))
allp=[p for p in X if INFO[p] in "12345"]; f=lambda ps:100*np.mean([.25<P[p]<.75 for p in ps]); print("all pages of all subjects in the middle half: %d of %d, %.1f%% [%.1f, %.1f]"%(sum(.25<P[p]<.75 for p in allp),len(allp),f(allp),*ci(boot(allp,f))))
print("where the middle plant pages sit: ",[(p,sheet(p),round(P[p],2),[(q,INFO[q],round(P[q],2)) for q in PL if sheet(q)==sheet(p) and q!=p]) for p in PL if .25<P[p]<.75])
r1=[p for p in H1]; qn=lambda p:ord(META[p]["Q"]); print("inside label 1 plants, place by gathering:",{k:round(np.mean([P[p] for p in r1 if META[p]["Q"]==k]),2) for k in sorted({META[p]["Q"] for p in r1})})
# 5: jars
PH=[p for p in X if INFO[p]=="1" and pl.get(p,{}).get("I")=="P"]; print("\njar pages",len(PH),"on sheets",Counter(sheet(p) for p in PH)); R=random.Random(4); pool=lambda q:[w for p in q for w in W[p]]; nw=1100
G=lambda q:list((lambda d:[d[sheet(p)].append(p) for p in q] and d)(defaultdict(list)).values())
def draw(q): g=G(q); return [p for _ in g for p in R.choice(g)]
def split(q): g=G(q); R.shuffle(g); return sum(g[::2],[]),sum(g[1::2],[])
sub=lambda ws,k=nw:[R.choice(ws) for _ in range(k)]
B2=[p for p in X if INFO[p]=="2" and pl[p].get("I")=="B"]; S3=[p for p in X if INFO[p]=="3" and pl[p].get("I")=="S"]; H3=[p for p in X if INFO[p] in "35" and pl[p].get("I")=="H"]; O=defaultdict(list); DF=[]
def some(q,k):
    g=G(q); R.shuffle(g); o=[]
    for z in g:
        o+=z
        if len(o)>=k: break
    return o[:k]
for _ in range(300):
    a1,a2=split(H1); b1,b2=split(H2); A,B=pool(a1),pool(b1); J=HW.mix(M(vec(sub(pool(draw(PH))))),A,B)
    pa,pb_=pool(some(a2,8)),pool(some(b2,6)); mx=HW.mix(M(vec([R.choice(pa if R.random()<.6 else pb_) for _ in range(nw)])),A,B); O["jars"].append(J); O["60/40 mix from few sheets (like the jars)"].append(mx); DF.append(J[1]-mx[1])
    O["plants 1, other sheets"].append(HW.mix(M(vec(sub(pool(some(a2,14))))),A,B)); O["plants 2, other sheets"].append(HW.mix(M(vec(sub(pool(b2)))),A,B)); O["bathing pages, label 2 (other subject)"].append(HW.mix(M(vec(sub(pool(some(draw(B2),14))))),A,B)); O["star pages, label 3 (other subject)"].append(HW.mix(M(vec(sub(pool(some(draw(S3),14))))),A,B)); O["plants, label 3 and 5"].append(HW.mix(M(vec(sub(pool(H3)))),A,B))
for k,z in O.items(): z=np.array(z); print(f"{k:44s} place {z[:,0].mean():.2f} [%.2f, %.2f] leftover {z[:,1].mean():.3f} [%.3f, %.3f]"%(*ci(z[:,0]),*ci(z[:,1])))
print("jars minus few-sheet mix, leftover %+.3f [%+.3f, %+.3f]"%(np.mean(DF),*ci(DF)))
ed=lambda w:w[-3:]==("e","d","y")
for t,q in (("jars",PH),("three+ middle plant pages",[p for p in PL if .25<P[p]<.75])): print(t,[(p,len(W[p]),sum(map(ed,W[p]))) for p in q])
f=lambda ps:100*np.mean([ed(w) for w in pool(ps)]); print("ends edy, percent: jars %.2f [%.2f, %.2f]; plants 1 %.2f; plants 2 %.1f [%.1f, %.1f]"%(f(PH),*ci(boot(PH,f)),f(H1),f(H2),*ci(boot(H2,f))))
