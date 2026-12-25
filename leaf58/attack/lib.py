import re,numpy as np
from collections import Counter,defaultdict
FN={"ZL":"data/raw/zl/ZL3b-n.txt","IT":"replication/IT2a-n.txt"}; LEAF=("f58r","f58v")
SG=[("cth","T"),("ckh","K"),("cph","P"),("cfh","F"),("ch","C"),("sh","S")]
Z=open(FN["ZL"],encoding="utf8",errors="replace").read()
META={}
for m in re.finditer(r"(?m)^<(f\w+)>\s*<!([^>]*)>",Z): META[m[1]]=dict(re.findall(r"\$(\w)=(\S)",m[2]))
def clean(t,alt=0,joincomma=False):
    t=t.replace("<->","."); t=re.sub(r"<[^>]*>","",t)
    t=re.sub(r"\[([^\]]*)\]",lambda m:m[1].split(":")[min(alt,m[1].count(":"))],t)
    t=re.sub(r"@\d+;?","?",t); t=re.sub(r"[{}'\s]","",t)
    if joincomma: t=t.replace(",","")
    for a,b in SG: t=t.replace(a,b)
    return [w for w in re.split(r"[.,]+",t) if w]
def load(f="ZL",**k):
    T=defaultdict(list);O=defaultdict(list)
    for l in open(FN[f],encoding="utf8",errors="replace"):
        m=re.match(r"<(f\w+)\.[^,>]*,(.)(\w)\w*[^>]*>\s*(.*)",l)
        if not m: continue
        q=clean(m[4],**k)
        if q: (T if m[3]=="P" else O)[m[1]].append((q,"<%>" in m[4]))
    return T,O
def g(n):
    m=META[n];h,i,l=m.get("H"),m["I"],m.get("L")
    if n in LEAF: return "leaf"
    if h=="1" and l=="A": return "A1"
    if (h=="3" and i=="S") or n=="f115r": return "S3"
    if h=="2": return {"B":"B2bath","H":"B2herb"}.get(i,"B2other")
    return {"3":"B3herb","4":"H4","5":"H5"}.get(h,"other")
fl=lambda L:[w for q,_ in L for w in q if "?" not in w]
def runs(T,N=370):
    G=defaultdict(list)
    for n in META:
        if n in T and n not in LEAF: G[g(n)]+=fl(T[n])
    return {k:[v[int(a):int(b)] for a,b in zip(c,c[1:])] for k,v in G.items() for c in [np.linspace(0,len(v),max(1,round(len(v)/N))+1)]}
def pr(ws):
    c=Counter()
    for w in ws:
        for a,b in zip("^"+w,w+"$"): c[a+b]+=1
    return c
def ent(P): return -(P*np.log2(np.where(P>0,P,1))).sum(-1)
def jsd(a,b):
    K=list(set(a)|set(b)); p=np.array([a.get(k,0) for k in K],float);q=np.array([b.get(k,0) for k in K],float);p/=p.sum();q/=q.sum(); return ent((p+q)/2)-(ent(p)+ent(q))/2
flat=lambda B:[w for b in B for w in b]
