"""Eyes or memory, corrected: a peak straight above also appears 2 and 3 lines away, so part of it is 'same place in the line'. Take off the same curve for lines 5 to 9 apart.
Decided after seeing measure.txt. Also inside the line. eyes2.py [file.txt ...] adds fakes."""
from measure import *
def curves(p):
    a=[field(p,d) for d in (1,2)]; f=[q for d in range(5,10) for q in field(p,d)]; return a,f
def st(P,k):
    s=lambda X:(lambda d,v:(v[abs(d)<=4].mean()-(v[(d<=-10)&(d>=-30)].mean()+v[(d>=10)&(d<=30)].mean())/2, v[(d<=-5)&(d>=-30)].mean()-v[(d>=5)&(d<=30)].mean(), v[abs(d)<=30].mean()))(*np.array(X).T)
    A=[q for a,_ in P for q in a[k]]; F=[q for _,f in P for q in f]; return 100*(np.array(s(A))-np.array(s(F)))
def go(pages,B_=300):
    P=[c for c in map(curves,pages) if c[0][0] and c[1]]; r=np.random.default_rng(1); o=[]
    for k in (0,1):
        v=st(P,k); b=np.array([st([P[i] for i in r.integers(0,len(P),len(P))],k) for _ in range(B_)]); o.append((v,np.nanpercentile(b,2.5,0),np.nanpercentile(b,97.5,0)))
    return len(P),o
def show(n,g):
    for k,(v,l,h) in enumerate(g[1]): print(f"{n:22s} {k+1} below  "+"  ".join(f"{t} {a:+.2f} [{b:+.2f},{c:+.2f}]" for t,a,b,c in zip(("peak","slope","level"),v,l,h)),g[0],"pages",flush=True)
if __name__=="__main__":
    for n,g in (("plants (A)","home"),("stars (B)","stars"),("bathing (B)","bath")): show(n,go(book(g)))
    show("all three",go(book("home")+book("stars")+book("bath"))); show("volunteers",go(outsiders()["volunteers"]))
