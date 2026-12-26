from lib import *
def tail(vw,frm):
    def e(w):
        i=max([k for k,c in enumerate(w) if c in vw],default=-1)
        if i<0: return w[-1:]
        return w[i:]
    return e
def lasttwo(vw): # last vowel-like sign plus the sign just before it
    def e(w):
        i=max([k for k,c in enumerate(w) if c in vw],default=-1); return w[-1:] if i<0 else w[max(0,i-1):]
    return e
def stems(T,maxl=4,it=12):
    """cut each word type in stem+ending so that few stems and few endings explain the word list (EM, no knowledge of the language)"""
    W=list({w for _,L in T for l in L for w in l}); cand={w:[(w[:len(w)-k],w[len(w)-k:]) for k in range(0,min(maxl,len(w)-1)+1)] for w in W}
    ps=Counter();pe=Counter()
    for w in W:
        for s,e in cand[w]: ps[s]+=1/len(cand[w]); pe[e]+=1/len(cand[w])
    for _ in range(it):
        a=Counter();b=Counter();ns=sum(ps.values());ne=sum(pe.values())
        for w in W:
            z=[(max(ps[s]-.5,1e-3)/ns*pe[e]/ne) for s,e in cand[w]]; t=sum(z)
            for (s,e),v in zip(cand[w],z): a[s]+=v/t; b[e]+=v/t
        ps,pe=a,b
    ns=sum(ps.values());ne=sum(pe.values()); M={w:max(cand[w],key=lambda c:max(ps[c[0]]-.5,1e-3)*pe[c[1]])[1] for w in W}; return lambda w:M[w] or "0"
mg=str.maketrans({"S":"C","t":"k","T":"K","P":"K","F":"K","p":"k","f":"k"}) 
mp=str.maketrans({"S":"C","t":"k","T":"K","F":"P","f":"p"})
def mapT(T,m): return [(n,[[w.translate(m) for w in l] for l in L]) for n,L in T]
import sys
for n in("Voynich","A","B","IT2a","skribe","Naibbe","Latin herbal","Latin medicine","Latin verse","Italian","Castilian","German"):
    T=load(n); v="oaye" if n in("Voynich","A","B","IT2a","skribe","Naibbe") else "aeiouy"; D=[("last 2 signs",T,last(2),25),("last 2, 60 commonest",T,last(2),60),("last 1 sign",T,last(1),25),("last 3 signs",T,last(3),25),("from last vowel-like on",T,tail(v,0),25),("one sign before that too",T,lasttwo(v),25),("ending found by data",T,stems(T),25)]
    if v=="oaye": U=mapT(T,mp); D+=[("twins merged, last 2",U,last(2),25),("twins merged, by data",U,stems(U),25),("all gallows merged, last 2",mapT(T,mg),last(2),25)]
    print(n)
    for lab,t,e,k in D: s=score(t,e,top=k); q=score(t,e,"start2",top=k); f=score(t,e,top=k,keep=lambda x:min(len(x["a"]),len(x["b"]))>3); print(f"   {lab:28s} {show(s)} | strict {show(q)} | words 4+ {show(f)}"+(f"   endings: {' '.join(s['t'][:14])}" if "data" in lab else ""),flush=True)
