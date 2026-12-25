"""Attack: own measures, written apart from outside.py. Works on his data shape; words become plain strings."""
import sys,math,random,re,json,types
from pathlib import Path
from collections import Counter,defaultdict
import numpy as np
ROOT=Path(__file__).resolve().parents[2]; sys.path.insert(0,str(ROOT/"data/raw/markelov"))
import voynich_scribe as vs
T=vs.Transcription; HIS=vs.Scribe.load_params(ROOT/"data/raw/markelov/ZL3b-n.params.json")
RAW=T.load(ROOT/"data/raw/zl/ZL3b-n.txt")
G={"home":("A","1","H"),"bath":("B","2","B"),"s2plants":("B","2","H"),"stars":("B","3","S"),"jars":("A","1","P")}
def sheets(g="home",comma=True,raw=RAW):
    r=raw if comma else [re.sub(r"(>\s.*)$",lambda m:re.sub(r",(?![^<\[]*[>\]])","",m[1]),l) if not l.startswith("#") and re.match(r"<f\w+\.",l) else l for l in raw]
    return T.select_bifolia(T.format(r),*G[g])
M=str.maketrans({}); 
def st(w):
    s="".join("*" if u[0] in "@{" else u for u in w)
    for a,b in (("cth","T"),("ckh","K"),("cph","P"),("cfh","F"),("ch","C"),("sh","S")): s=s.replace(a,b)
    return s
def plain(t): return [[[(p,[st(w) for w in l]) for p,l in g["lines"]] for g in b["pages"]] for b in t]
from functools import lru_cache
@lru_cache(400000)
def ed(a,b): # 1 - normalised edit distance
    p=list(range(len(b)+1))
    for i,x in enumerate(a,1):
        q=[i]
        for j,y in enumerate(b,1): q.append(min(p[j]+1,q[-1]+1,p[j-1]+(x!=y)))
        p=q
    return 1-p[-1]/max(len(a),len(b))
def simed(a,b): return ed(a,b) if a<=b else ed(b,a)
def near(P,lo,hi,skipedge=False,skiptop=False):
    """mean likeness of words lo..hi apart over mean of all pairs of the page, %; edges/top lines can be dropped as pair members (distance still counts them)"""
    o=n=e=0.
    for p in P:
        W=[(w,not((skipedge and j in(0,len(l)-1)) or (skiptop and t))) for t,l in p for j,w in enumerate(l)]; k=[w for w,v in W if v]
        if len(k)<30: continue
        S=[simed(k[i],k[j]) for i in range(len(k)) for j in range(i)]; m=sum(S)/len(S)
        for d in range(lo,hi+1):
            for a,b in zip(W,W[d:]):
                if a[1] and b[1]: o+=simed(a[0],b[0]); e+=m; n+=1
    return 100*(o/e-1)
def nextline(P,skipedge=False,skiptop=False):
    a=b=w=0.
    for p in P:
        L=[[x for j,x in enumerate(l) if not(skipedge and j in(0,len(l)-1))] for t,l in p if not(skiptop and t)]; L=[l for l in L if l]; s={}
        for i in range(len(L)):
            for j in range(i): 
                if i-j==1 or i-j>=5: s.setdefault(i-j==1,[]).append((sum(simed(x,y) for x in L[i] for y in L[j]),len(L[i])*len(L[j])))
        if len(s)<2: continue
        f=lambda q:sum(x for x,_ in q)/sum(y for _,y in q); k=sum(y for _,y in s[True]); a+=k*f(s[True]); b+=k*f(s[False]); w+=k
    return 100*(a/b-1)
def table(Sh,first=True):
    o=Counter()
    for b in Sh:
        for p in b:
            for _,l in p:
                for i,(u,v) in enumerate(zip(l,l[1:])):
                    if first or i: o[u[-1],v[0]]+=1
    return o
def pmi(o,add=1):
    a=Counter();b=Counter()
    for (x,y),v in o.items(): a[x]+=v;b[y]+=v
    n=sum(o.values()); return {(x,y):(math.log((o[x,y]+add)/(a[x]*b[y]/n+add)),a[x]*b[y]/n) for x in a for y in b}
def corr(o,ref):
    t=pmi(o); r=pmi(ref); k=[q for q,(v,x) in r.items() if x>=5]; A=np.array([r[q][0] for q in k]); B=np.array([t.get(q,(0,0))[0] for q in k]); w=np.sqrt([r[q][1] for q in k]); A=A-np.average(A,weights=w); B=B-np.average(B,weights=w)
    return float((w*A*B).sum()/math.sqrt((w*A*A).sum()*(w*B*B).sum()+1e-12))
def z2(o,ref):
    """second way: how many bits per join the reference table of joins saves on this text over reference margins (fair-size free): mean log2 P_ref(v|u)/P_ref(v)"""
    a=Counter();b=Counter()
    for (x,y),v in ref.items(): a[x]+=v;b[y]+=v
    n=sum(ref.values()); s=0
    for (x,y),v in o.items():
        pb=(b[y]+.5)/(n+15); s+=v*math.log2(((ref[x,y]+10*pb)/(a[x]+10))/pb)
    return s/sum(o.values())
def toppf(P):
    a=[any(c in "pfPF" for c in w) for p in P for t,l in p if t for w in l[1:]]; b=[any(c in "pfPF" for c in w) for p in P for t,l in p if not t for w in l[1:-1]]; return 100*(np.mean(a)-np.mean(b))
def paras(P):
    o=[]
    for p in P:
        c=[]
        for t,l in p:
            if t: o.append(c); c=[]
            else: c.append("q" if l[0][0]=="q" else l[0][0])
        o.append(c)
    return [c for c in o if len(c)>1]
def above(P):
    o=e=0.
    for c in paras(P):
        k=Counter(c); n=len(c); o+=sum(x==y for x,y in zip(c,c[1:])); e+=sum(v*(v-1) for v in k.values())/n
    return math.log2((o+1)/(e+1))
def oqo(P):
    s=n=0
    for c in paras(P):
        for x,y in zip(c,c[1:]):
            if {x,y}<={"o","q"}: n+=1; s+=x!=y
    return 100*(s+.5)/(n+1),n
def all_(Sh,ref):
    P=[p for b in Sh for p in b]; o=table(Sh); s,n=oqo(P)
    return dict(near2_5=near(P,2,5),near2_5_noedge=near(P,2,5,True),near2_5_notop=near(P,2,5,False,True),near6_20=near(P,6,20),next_line=nextline(P),next_line_noedge=nextline(P,True),next_line_notop=nextline(P,False,True),join_corr=corr(o,ref),join_bits=z2(o,ref),top_pf=toppf(P),above=above(P),o_qo=s,n_oqo=n)
def jackk(Sh,ref):
    f=all_(Sh,ref); o=[all_(Sh[:i]+Sh[i+1:],ref) for i in range(len(Sh))]; n=len(o); return f,{k:math.sqrt((n-1)/n*sum((x[k]-np.mean([y[k] for y in o]))**2 for x in o)) for k in f}
