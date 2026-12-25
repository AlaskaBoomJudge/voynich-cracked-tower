import sys; sys.path.insert(0,'.')
from key2 import *
def voy2(f,hands):
    "like voy() but keeps '?'/'@' words in place and all lines"
    P=[];h=None;t=open(R+f,encoding="utf8",errors="replace").read()
    for l in t.split("\n"):
        if m:=re.match(r"<(f\w+)>\s*<!(.*)>",l): h=(re.search(r"\$H=(\S)",m[2]) or [0,"0"])[1]; P.append([]); continue
        m=re.match(r"<f\w+\.\w+,(.)P(.)>\s*(.*)",l)
        if m and h in hands:
            s=m[3]; end="<$>" in s; beg="<%>" in s; s=re.sub(r"\[([^:\]]*):[^\]]*\]",r"\1",s); s=re.sub(r"<->",".",s); s=re.sub(r"<[^>]*>|[{}']","",s)
            w=[x for x in re.split(r"[.,\s]+",s) if x]
            for a,b in(("ch","C"),("sh","S")): w=[x.replace(a,b) for x in w]
            if w: P[-1].append((w,beg,end,m[1]+m[2]))
    return [p for p in P if len(p)>4]
ZL,IT="zl/ZL3b-n.txt","../../replication/IT2a-n.txt"
