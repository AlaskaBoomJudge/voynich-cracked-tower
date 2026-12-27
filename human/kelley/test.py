import sys,csv,random; sys.path[:0]=["handmade","drawings","battle/round2","battle"]
import run as H, collections, numpy as np
from detective import cos
def kelley():
    C=collections.OrderedDict(); call=None
    for r in csv.DictReader(open("data/raw/kelley/ms3188.csv",encoding="utf-8-sig")):
        call=r["call"] or call; w=[H.cl(r[f"w{i}"]) for i in range(1,21)]; w=[x for x in w if x]
        if w: C.setdefault(call,[]).append((False,[(x,False) for x in w]))
    for L in C.values(): L[0]=(True,L[0][1])
    return {k:L for k,L in C.items() if sum(len(r) for _,r in L)>=60}
def cut(U,n=95):
    o={}
    for k,L in U.items():
        X=[];c=0
        for l in L:
            if c>=n: break
            X.append(l); c+=len(l[1])
        if c>=60: o[k]=X
    return o
def twin(L,m,rg,reps=100):
    rows=[[w if w and len(w)>=m else None for w,_ in r] for _,r in L]; pool=[w for r in rows for w in r if w]
    f=lambda R:np.array([[H.near(a,b)==1,a==b] for r in R for a,b in zip(r,r[1:]) if a and b]+[[0,0]]).sum(0)
    o=f(rows); e=np.zeros(2)
    for _ in range(reps): rg.shuffle(pool); it=iter(pool); e+=f([[next(it) if w else None for w in r] for r in rows])/reps
    return [*o[:1],*e[:1],o[1],e[1]]
def above(L):
    f=[r[0][0][0] for op,r in L if not op and r[0][0]]; n=len(f); c=collections.Counter(f)
    return [sum(a==b for a,b in zip(f,f[1:])),(n-1)*sum(v*(v-1) for v in c.values())/(n*(n-1))] if n>3 else [0,0]
def level(L):
    R=[[tuple(w) for w,_ in r[1:-1] if w and len(w)>1] for op,r in L if not op]; s=lambda a,b:np.mean([cos(x,y) for x in a for y in b]); I=[(i,j) for i in range(len(R)) for j in range(i) if R[i] and R[j]]; a=[s(R[i],R[j]) for i,j in I if i-j==1]; b=[s(R[i],R[j]) for i,j in I if i-j>=4]
    return 100*(np.mean(a)-np.mean(b)) if a and b else np.nan
def ci(X,f,rg):
    X=np.array(X,float); v=[f(X[rg.integers(0,len(X),len(X))]) for _ in range(2000)]; return "%.2f [%.2f, %.2f]"%(f(X),*np.nanpercentile(v,[2.5,97.5]))
V=H.hand(); P="data__voynich-units__herbal__pliny_the_elder.naturalis_historia.part.5.books_21-25.tess"
T={"Kelley, dictated":kelley(),"Voynich A":cut(H.voyn("ZL","A")),"Voynich B":cut(H.voyn("ZL","B")),"Volunteers":cut(V),"Latin (Pliny)":cut(H.wrapped(P,V,True))}
q=lambda i:lambda X:X[:,i].sum()/max(X[:,i+1].sum(),1e-9); mean=lambda X:np.nanmean(X); rp=random.Random(3); rg=np.random.default_rng(3)
for n,U in T.items():
    t2=[twin(L,2,rp) for L in U.values()]; t3=[twin(L,3,rp) for L in U.values()]; ab=[above(L) for L in U.values()]; e=[[x[0]] for x in H.B(U,0)]; z=[[x[0]] for x in H.B(U,1)]; lv=[[level(L)] for L in U.values()]
    print(f"\n{n}: {len(U)} units, {sum(1 for L in U.values() for _,r in L for w,_ in r if w)} words, mean letters {np.mean([len(w) for L in U.values() for _,r in L for w,_ in r if w]):.1f}")
    print("  near-twin next door, words of 2+ letters  ",ci(t2,q(0),rg),"| 3+ letters",ci(t3,q(0),rg),"count",sum(x[0] for x in t3)); print("  same word twice running                    ",ci(t2,q(2),rg),"count",sum(x[2] for x in t2))
    print("  row starts like the row above              ",ci(ab,q(0),rg)); print("  special row starts",ci(e,mean,rg),"  special row ends",ci(z,mean,rg)); print("  like the row above, points                 ",ci(lv,mean,rg),flush=True)
