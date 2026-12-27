"""Shared loading. Own code. Units = folded sheets, running text only, sign pairs inside words, first and last word of a line left out."""
import sys,re,json; sys.path[:0]=["order","crazy/cloth-tune"]
import numpy as np; from collections import Counter,defaultdict
from lib import PG,M
def itpages():
    from load import signs
    P=defaultdict(list)
    for l in open("replication/IT2a-n.txt",encoding="utf8",errors="replace"):
        m=re.match(r"<(f\w+)\.\w+,.P.>\s*(.*)",l.rstrip("\n"))
        if not m: continue
        s=re.sub(r"\[([^:\]]*):[^\]]*\]",r"\1",m[2]); s=re.sub(r"<!.*?>","",s); s=re.sub(r"<->",".",s); s=re.sub(r"<[^>]*>|[{}']","",s); s=re.sub(r"@\d+;?","?",s)
        P[m[1]].append([signs(x) for x in re.split(r"[.,\s]+",s) if x])
    return P
def cnt(L):
    c=Counter()
    for l in L:
        for w in l[1:-1]: c.update(w[i:i+2] for i in range(len(w)-1) if "?" not in w[i:i+2])
    return c
def build(src="ZL",minw=150):
    T={n:[l for l,_,_ in L] for n,L in PG.items()} if src=="ZL" else itpages()
    S=defaultdict(lambda:defaultdict(list)); 
    for n in PG:
        m=dict(M[n])
        if not re.match(r"f\d+[rv]\d?$",n) or not m.get("B") or not m.get("L") or n not in T: continue
        if n=="f115r": m["H"]="3"
        S[m["Q"]+m["B"]][int(re.match(r"f(\d+)",n)[1])].append((n,T[n],m))
    U=[]
    for k,v in S.items():
        ps=sum(v.values(),[]); 
        # sheet list fixed by the ZL word count, so both readings use the same sheets
        if sum(len(l) for n,_,_ in ps for l,_,_ in PG[n])<minw: continue
        t=lambda x:Counter(p[2].get(x) for p in ps).most_common(1)[0][0]
        U.append(dict(k=k,Q=k[0],fol=sorted(v),lv=[[l for _,L,_ in v[f] for l in L] for f in sorted(v)],pg=[(n,L) for n,L,_ in ps],L=t("L"),H=t("H"),I=t("I"),n=sum(len(l) for _,L,_ in ps for l in L)))
        U[-1]["g"]=U[-1]["H"]+U[-1]["L"]+"-"+{"H":"plants","B":"bathing","S":"stars","P":"jars"}.get(U[-1]["I"],"other")
    V=sorted({x for u in U for lv in u["lv"] for x in cnt(lv)}); ix={v:i for i,v in enumerate(V)}
    def raw(L):
        a=np.zeros(len(V))
        for k,c in cnt(L).items(): a[ix[k]]=c
        return a
    for u in U: u["cl"]=[raw(x) for x in u["lv"]]; u["c"]=sum(u["cl"])
    return U,V,raw
def sq(c): c=np.asarray(c,float); return np.sqrt(c/np.maximum(c.sum(-1,keepdims=True),1))
def r2(a,b): return float(np.corrcoef(a,b)[0,1])
def rk(x): return np.argsort(np.argsort(x)).astype(float)
unit=lambda v:v/np.linalg.norm(v)
