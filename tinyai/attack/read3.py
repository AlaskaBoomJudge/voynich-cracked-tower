"""Own parser for the three readings; running text only."""
from common import *
FILES={"ZL":"data/raw/zl/ZL3b-n.txt","IT2a":"replication/IT2a-n.txt","RF1b":"replication/RF1b-er.txt"}
def enc(w):
    for a,b in(("cth","T"),("ckh","K"),("cph","P"),("cfh","F"),("ch","C"),("sh","S")): w=w.replace(a,b)
    return w
def parse(t,join=False):
    """[(word, drawing gap after)]"""
    t=re.sub(r"<!.*?>","",t); t=t.replace("<->","|"); t=re.sub(r"<[^>]*>","",t); t=re.sub(r"\s","",t)
    t=re.sub(r"\[([^:\]]*):[^\]]*\]",r"\1",t); t=re.sub(r"@\d+;?","?",t); t=re.sub(r"[{}']","",t); t=t.replace(",","" if join else ".")
    o=[]
    for part in t.split("|"):
        w=[x for x in part.split(".") if x]
        for i,x in enumerate(w): o.append([enc(x),False])
        if o: o[-1][1]=True
    if o: o[-1][1]=False
    return o
def load(name,join=False):
    X=[]
    for l in open(FILES[name],encoding="latin-1"):
        m=re.match(r"<(f\w+)\.(\w+),.(.).?>\s*(.*)",l)
        if m and m[3]=="P" and m[1] in meta:
            w=parse(m[4],join)
            if w: X.append((m[1],m[2],w))
    return X
