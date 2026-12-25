"""Pages for both tests. A page = dict(sheet, lines=[list of words]); a word = string of signs, '?' = unreadable sign (keeps its place)."""
import re,os,random
from collections import defaultdict
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),"..","..")
F={"ZL":"data/raw/zl/ZL3b-n.txt","IT":"replication/IT2a-n.txt"}
def signs(s): 
    for a,b in(("cth","T"),("ckh","K"),("cph","P"),("cfh","F"),("ch","C"),("sh","S")): s=s.replace(a,b)
    return s
def voy(which,hands):
    P=[];on=False
    for l in open(os.path.join(R,F[which]),encoding="utf8",errors="replace"):
        l=l.rstrip("\n")
        if m:=re.match(r"<(f\w+)>\s*<!(.*)>",l):
            a=dict(re.findall(r"\$(\w)=(\S)",m[2])); on=a.get("H","0") in hands
            if on: P.append(dict(name=m[1],sheet=a.get("Q","")+a.get("B",""),lines=[],top=[],cut=[]))
            continue
        m=re.match(r"<f\w+\.\w+,(.)P(.)>\s*(.*)",l)
        if not(m and on): continue
        s=m[3]; top="<%>" in s
        s=re.sub(r"\[([^:\]]*):[^\]]*\]",r"\1",s); s=re.sub(r"<!.*?>","",s); s=s.replace("<->","|"); s=re.sub(r"<[^>]*>|[{}']","",s); s=re.sub(r"@\d+;?","?",s)
        ws=[];cut=None
        for k,part in enumerate(s.split("|")):
            if k==1: cut=len(ws)
            ws+=[signs(x) for x in re.split(r"[.,\s]+",part) if x]
        if len(ws)>1: P[-1]["lines"].append(ws);P[-1]["top"].append(top);P[-1]["cut"].append(len(ws) if cut is None else cut)
    return [p for p in P if len(p["lines"])>4]
def text(path,n=25,maxl=2600,per=0):
    L=[re.findall(r"[^\W\d_]+",l) for l in open(os.path.join(R,path),encoding="utf8",errors="replace")]
    L=[l if any(c in "CSTKPF" for w in l for c in w) and per==0 else [w.lower() for w in l] for l in L]
    if per:                                   # prose books: re-line to Voynich-like lines
        w=[x for l in L for x in l];L=[w[i:i+per] for i in range(0,len(w)-per,per)]
    L=[l for l in L if len(l)>1][:maxl]
    return mk(L,n)
def mk(L,n=25):
    return [dict(name=str(i),sheet=str(i//(4*n)),lines=L[i:i+n],top=[k%8==0 for k in range(len(L[i:i+n]))],cut=[len(x) for x in L[i:i+n]]) for i in range(0,len(L)-4,n)]
def swapped(P,r,near=0,sweeps=1):
    """Habit-keeping fake: words trade places only on the same page, with the same first and last sign, same place in line (first, last, middle) and top line or not.
    near>0: only inside blocks of that many lines."""
    out=[]
    for p in P:
        L=[list(l) for l in p["lines"]];g=defaultdict(list);ph=r.randrange(near) if near else 0
        for i,l in enumerate(L):
            for j,w in enumerate(l): g[w[0],w[-1],0 if j==0 else 2 if j==len(l)-1 else 1,p["top"][i],(i+ph)//near if near else 0].append((i,j))
        for v in g.values():
            w=[L[i][j] for i,j in v];r.shuffle(w)
            for (i,j),x in zip(v,w): L[i][j]=x
        out.append({**p,"lines":L})
    return out
if __name__=="__main__":
    for f in F:
        for h in("1","2","3","23"):
            P=voy(f,h);print(f,h,len(P),"pages",len({p["sheet"] for p in P}),"sheets",sum(len(p["lines"]) for p in P),"lines",sum(len(w) for p in P for l in p["lines"] for w in l),"signs")
    print(voy("ZL","1")[0]["lines"][:3])
