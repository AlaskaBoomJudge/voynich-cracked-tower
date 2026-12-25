"""Do two independent roads lead to the same 'vowels'? Road 1 = groups at the meeting of words. Road 2 = Sukhotin's method (vowels are the signs that stand beside the others) INSIDE words only.
Controls for road 1: random joining tables, other languages, Naibbe, self-copying."""
from four import *
from practice import UN,PR,RH
def sukh(P):
    W=[x for p in P for l in p for x in l[0]]; c=Counter("".join(W)); A=[a for a,v in c.items() if v>.003*sum(c.values())]; ix={a:i for i,a in enumerate(A)}; M=np.zeros((len(A),)*2)
    for w in W:
        for a,b in zip(w,w[1:]):
            if a in ix and b in ix and a!=b: M[ix[a],ix[b]]+=1; M[ix[b],ix[a]]+=1
    s=M.sum(1); v=[]
    while s.max()>0:
        i=int(s.argmax()); v.append(A[i]); s=s-2*M[:,i]; s[i]=-1e18
    return "".join(v)
def rc(f): return [[(l.split(),0,0,0) for l in open(f"../recut/{f}.txt",encoding="utf8") if len(l.split())>1]]
def agree(v,a): # share of signs put on matching sides, best naming
    s=[(x in v)==(x in a[0]) for x in a[0]+a[1]]; m=np.mean(s); return max(m,1-m)
T={**UN,**PR,**{k:RH[k] for k in list(RH)[:2]+list(RH)[3:]},"German":rc("texts/german_clean"),"Italian":rc("texts/italian_clean"),"Spanish":rc("texts/spanish_clean"),"Paris French":rc("texts3/Paris_fr."),"Naibbe":rc("texts/naibbe"),"self-copying":rc("texts/selfcopy_1")}
for t,f in(("ZL","zl/ZL3b-n.txt"),("IT","../../replication/IT2a-n.txt")):
    for h in("1","2","3"): T[f"Voynich {t} {h}"]=voy(f,h)
print("text | tie % | two groups explain | ends | starts | inside-word vowels (Sukhotin) | agreement ends, starts")
for n,P in T.items():
    s,a,b,S=groups(P); v=sukh(P); p=[(x[-1],y[0]) for q in P for l in q for x,y in zip(l[0],l[0][1:])]; print(f"{n:24s} {share(p) if 0 else 0:.0f} {s:.2f} | {a} | {b} | {v} | {agree(v,a):.2f} {agree(v,b):.2f}",flush=True)
# random tables of the Voynich's size: how much do two groups explain by themselves?
P=T["Voynich ZL 2"]; p=[(x[-1],y[0]) for q in P for l in q for x,y in zip(l[0],l[0][1:])]; A=[x for x,c in Counter(a for a,_ in p).items() if c>40]; B=[x for x,c in Counter(b for _,b in p).items() if c>40]; T0=np.array([[sum(1 for z in p if z==(x,y)) for y in B] for x in A],float); E=T0.sum(1,keepdims=True)*T0.sum(0,keepdims=True)/T0.sum(); r=T0/E; o=[]
for k in range(40):
    q=E*rng.permutation(np.maximum(r,.02).ravel()).reshape(r.shape); q=rng.poisson(q); L=[([A[i]],0) for i in range(0)]; prs=[(A[i],B[j]) for i in range(len(A)) for j in range(len(B)) for _ in range(q[i,j])]; o.append(groups([[([a,b],0,0,0) for a,b in prs]])[0])
print("same strengths dealt out at random over the table: two groups explain",np.round(np.percentile(o,[5,50,95,100]),2))
