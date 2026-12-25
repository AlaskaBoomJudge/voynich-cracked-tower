"""As matched.py, but keeps five counts per page: same / one-edit neighbours, each for short (<5) and long words, and runs of three alike."""
import sys,matched as m
from matched import *
def cnt(L):
    c=np.zeros(5,int)
    for l in L:
        u=[like(x,y) for x,y in zip(l,l[1:])]
        for q,(x,y) in zip(u,zip(l,l[1:])):
            if q!=(0,0): c[(0 if q[0] else 2)+(min(len(sq(x)),len(sq(y)))>=5)]+=1
        for a,b in zip(u,u[1:]): c[4]+=a!=(0,0) and b!=(0,0)
    return c
W_=np.array([2,2,1,1,2])
def match(P,r,miss):
    out=[]
    for p in P:
        t=cnt(p["L"]);q=swap([p],r,5)[0];L=q["L"];g=defaultdict(list);ph=r.randrange(5)
        for i,l in enumerate(L):
            for j,w in enumerate(l): g[w[0],w[-1],j==0,j==len(l)-1,p["top"][i],(i+ph)//5].append((i,j))
        g=[v for v in g.values() if len(v)>1];c=cnt(L);cum=np.cumsum([len(v) for v in g]).tolist();e=(W_*abs(c-t)).sum()
        for _ in range(6000):
            if e==0 or not g: break
            v=r.choices(g,cum_weights=cum)[0];(i,j),(k,n)=r.sample(v,2)
            if L[i][j]==L[k][n]: continue
            R_={i,k};o=cnt([L[x] for x in R_]);L[i][j],L[k][n]=L[k][n],L[i][j];C=c+cnt([L[x] for x in R_])-o;E=(W_*abs(C-t)).sum()
            if E<=e: c,e=C,E
            else: L[i][j],L[k][n]=L[k][n],L[i][j]
        miss.append(abs(c-t).sum());out.append(q)
    return out
if __name__=="__main__":
    m.matched=match
    for h,f,B in (a.split(",") for a in sys.argv[1:]):
        P=voy(f,h)
        if h!="1": print("counts real",sum(cnt(p["L"]) for p in P),"plain chance",np.mean([sum(cnt(p["L"]) for p in swap(P,random.Random(s),5)) for s in range(20)],0).round(1),flush=True)
        go(f"{f} scribe {h}",P,int(B),False)
