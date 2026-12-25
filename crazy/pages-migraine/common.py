"""Shared parser: pages with sheet, scribe, section and paragraph lines."""
import re,os,collections
HERE=os.path.dirname(os.path.abspath(__file__)); R=os.path.join(HERE,"..","..")
F={"ZL":"data/raw/zl/ZL3b-n.txt","IT":"replication/IT2a-n.txt"}
def pages(which):
    P=[]
    for l in open(os.path.join(R,F[which]),encoding="utf8",errors="replace"):
        m=re.match(r"<(f\w+)>\s*<!(.*)>",l)
        if m:
            g=lambda k:(re.search(r"\$%s=(\S)"%k,m[2]) or [0,"0"])[1]
            P.append(dict(name=m[1],sheet=g("Q")+g("B"),leaf=re.match(r"f(\d+|Ros)",m[1])[1],hand=g("H"),sec=g("I"),lines=[],idx=len(P))); continue
        m=re.match(r"<f\w+\.\w+,(.)P(.)>\s*(.*)",l)
        if m and P:
            s=m[3]; beg="<%>" in s; end="<$>" in s
            s=re.sub(r"\[([^:\]]*):[^\]]*\]",r"\1",s); s=s.replace("<->","."); s=re.sub(r"<[^>]*>|[{}']","",s)
            w=[x.replace("ch","C").replace("sh","S") for x in re.split(r"[.,\s]+",s) if x and "?" not in x and "@" not in x]
            if w: P[-1]["lines"].append((w,beg,end))
    return P
if __name__=="__main__":
    for k in F:
        P=pages(k); print(k,len(P),"pages; paragraph words >=40:",sum(sum(len(l[0]) for l in p["lines"])>=40 for p in P))
        c=collections.Counter()
        for p in P:
            n=sum(len(l[0]) for l in p["lines"])
            if n>=40: c[p["hand"]+p["sec"]]+=1; c["lines "+p["hand"]]+=len(p["lines"]); c["words "+p["hand"]]+=n
        print(sorted(c.items()))
