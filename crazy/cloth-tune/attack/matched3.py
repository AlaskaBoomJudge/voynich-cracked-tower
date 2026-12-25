"""Keeps per page: neighbours the same, one edit apart, sharing the last 3 signs, sharing the first 3 signs (e/i runs once). Also: how many of the one-distance stretches need a doubled word at all?"""
import sys,matched as m
from matched import *
@functools.lru_cache(None)
def ft(x,y):
    s,o=like(x,y);a=sq(x);b=sq(y);return np.array([s,o,int(a[-3:]==b[-3:] and len(a)>2),int(a[:3]==b[:3] and len(b)>2)])
def cnt(L):
    c=np.zeros(4,int)
    for l in L:
        for x,y in zip(l,l[1:]): c+=ft(x,y)
    return c
W_=np.array([2,1,1,1])
def match(P,r,miss):
    out=[]
    for p in P:
        t=cnt(p["L"]);q=swap([p],r,5)[0];L=q["L"];g=defaultdict(list);ph=r.randrange(5)
        for i,l in enumerate(L):
            for j,w in enumerate(l): g[w[0],w[-1],j==0,j==len(l)-1,p["top"][i],(i+ph)//5].append((i,j))
        g=[v for v in g.values() if len(v)>1];c=cnt(L);cum=np.cumsum([len(v) for v in g]).tolist();e=(W_*abs(c-t)).sum()
        for _ in range(4000):
            if e==0 or not g: break
            v=r.choices(g,cum_weights=cum)[0];(i,j),(k,n)=r.sample(v,2)
            if L[i][j]==L[k][n]: continue
            R_={i,k};o=cnt([L[x] for x in R_]);L[i][j],L[k][n]=L[k][n],L[i][j];C=c+cnt([L[x] for x in R_])-o;E=(W_*abs(C-t)).sum()
            if E<=e: c,e=C,E
            else: L[i][j],L[k][n]=L[k][n],L[i][j]
        miss.append(abs(c-t).sum());out.append(q)
    return out
def need(P,L):
    a=b=0
    for p in P:
        s="";own=[];dbl=set();k=0
        for l in p["L"]:
            for j,w in enumerate(l):
                w_=sq(w);s+=w_;own+=[k]*len(w_)
                if j and like(l[j-1],w)!=(0,0): dbl.add(k)     # word k is (nearly) the word before it
                k+=1
        x=np.frombuffer(s.encode("latin1","replace"),np.uint8);q=pat(x,L);rep=(q>0).sum(1);one=q.max(1)==np.where(q>0,q,99).min(1)
        for i in np.flatnonzero((rep>=3)&one):
            a+=1;b+=any(own[c] in dbl and own[c]-1>=own[i] for c in range(i,i+L))
    return b,a
if __name__=="__main__":
    m.matched=match
    for a in sys.argv[1:]:
        h,f,B=a.split(",");P=voy(f,h)
        for L in(9,12): b,n=need(P,L);print(f"{f} scribe {h}: one-distance stretches of {L}: {n}, of which touching a same or one-edit neighbour pair {b} = {b/n:.2f}")
        print("counts same, one edit, same ending, same beginning: real",sum(cnt(p["L"]) for p in P),"plain chance",np.mean([sum(cnt(p["L"]) for p in swap(P,random.Random(s),5)) for s in range(20)],0).round(1),flush=True)
        go(f"{f} scribe {h}",P,int(B),False)
