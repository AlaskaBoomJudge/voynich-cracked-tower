from lib import *
from practice import UN
import io,contextlib
with contextlib.redirect_stdout(io.StringIO()): exec(open("attack/vowels/shape.py",encoding="utf8").read().split('print("text class')[0])
D=[(t+h,voy(f,h)) for t,f in VO for h in "123"]
print("curve preset, stress tests: share of tie (chance p) all | gallows k t p f dropped | y row dropped | ends relabelled only p, starts relabelled only p | only y-vs-rest at ends with curve starts | curve+curve lift for each end sign")
for n,P in D:
    T,A,B=tab(pairs(P));o=[]
    cc=lambda L:np.array([x in CUR for x in L],int)
    for da,db in(("",""),("","ktpf"),("y","")):
        i=[k for k,x in enumerate(A) if x not in da];j=[k for k,x in enumerate(B) if x not in db or not db];t=T[np.ix_(i,j)];a=cc([A[k] for k in i]);b=cc([B[k] for k in j]);s,p,m=relabel(t,a,b);o.append(f"{s:.2f} ({p:.4f})")
    a,b=cc(A),cc(B);f=mi(T);s=mi(two(T,a,b))/f
    pa=[mi(two(T,np.isin(range(len(A)),c).astype(int),b))/f>=s-1e-12 for c in itertools.combinations(range(len(A)),a.sum())];pb=[mi(two(T,a,np.isin(range(len(B)),c).astype(int)))/f>=s-1e-12 for c in itertools.combinations(range(len(B)),b.sum())]
    y=np.array([x=="y" for x in A],int);E=exp(T)
    print(n," | ".join(o),"|",f"{np.mean(pa):.3f} {np.mean(pb):.4f} | {mi(two(T,y,b))/f:.2f} |"," ".join(f"{x}{'c' if x in CUR else 'l'}:{T[k,b==1].sum()/E[k,b==1].sum():.2f}" for k,x in enumerate(A)),flush=True)
print("same side in both places? signs seen both as end and start; sound rule wants avoidance = same class")
for n,P in D+[(k,UN[k]) for k in("Vergil","Ovid","Macer","Aegidius")]:
    T,A,B=tab(pairs(P));_,a,b=best(T);X=two(T,a.astype(int),b.astype(int));E=two(exp(T),a.astype(int),b.astype(int))
    if X[0,0]>E[0,0]: b=1-b
    c=[x for x in A if x in B];u=np.array([a[A.index(x)] for x in c]);v=np.array([b[B.index(x)] for x in c]);m=(u==v).mean();z=np.mean([(R.permutation(b)[[B.index(x) for x in c]]==u).mean()>=m-1e-9 for _ in range(4000)])
    print(f"{n:9s} {''.join(c)} same side {int((u==v).sum())}/{len(c)} luck {z:.3f}; differ: {''.join(x for x,k in zip(c,u==v) if not k)}")
