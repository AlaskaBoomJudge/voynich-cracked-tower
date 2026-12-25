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
