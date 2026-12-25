from carry import *
def swap(T,page=False):
    """swap words that share first two signs, last two signs, place in line (first/last/inside) and section [and page]: joins and line places stay exactly"""
    o=[(n,[(list(l[0]),)+l[1:] for l in L]) for n,L in T]; G={}
    for p,(nm,L) in enumerate(o):
        m=meta.get(nm,{}); g=p if page else m.get("H","?")+m.get("L","?")+m.get("I","?")
        for r,l in enumerate(L):
            for i,w in enumerate(l[0]): G.setdefault((g,w[:2],w[-2:],i==0,i==len(l[0])-1),[]).append((p,r,i))
    for v in G.values():
        x=[o[p][1][r][0][i] for p,r,i in v]
        for (p,r,i),j in zip(v,R0.permutation(len(v))): o[p][1][r][0][i]=x[j]
    return o
for nm,s in(("2+3","23"),("1","1")):
    T=[p for p in P if meta[p[0]].get("H","") in tuple(s)]
    for kd in("next","prev"):
        t=1000*carry(T,kd)
        for pg in(False,True): z=1000*np.array([carry(swap(T,pg),kd) for _ in range(40)]); print(nm,kd,"own/other %.1f / %.1f"%tuple(t),"| words swapped keeping joins and line place, within","page" if pg else "section","mean",z.mean(0).round(1),"sd",z.std(0).round(1),"z",((t-z.mean(0))/z.std(0)).round(1),flush=True)
# range of the score by redrawing words from the Voynich cut into the sections, and with own-page bias removed
b=[]
for h in range(200):
    ix=np.sort(R0.integers(0,len(Q),len(Q))); 
    if h<30: b.append([carry([Q[i] for i in sorted(set(ix))],k) for k in("next","prev","place")])
b=1000*np.array(b); print("Voynich 2+3, about 63% of pages, own/other: next, prev, place\n mean",b.mean(0).round(1).tolist(),"sd",b.std(0).round(1).tolist())
