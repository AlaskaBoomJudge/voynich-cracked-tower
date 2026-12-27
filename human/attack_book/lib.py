"""Own reader (no shared code). Lines of running text: page, line no, paragraph top, last line, word list of tokens, gaps kept."""
import re,collections
F={"ZL":"data/raw/zl/ZL3b-n.txt","IT":"replication/IT2a-n.txt","RF":"replication/RF1b-er.txt"}
TOK=re.compile(r"\{[^}]*\}|@\d+;|c[tkpf]h|ch|sh|i+[nrlm]?|e+|.")
FINE=re.compile(r"\{[^}]*\}|@\d+;|.")
def read(f="ZL",comma=True,tok=TOK):
    P=collections.OrderedDict(); H={}; end=True
    for r in open(F[f],encoding="utf8",errors="replace"):
        h=re.match(r"<(f\w+)>\s+(.*)",r)
        if h: H[h[1]]=dict(re.findall(r"\$(\w)=(\w)",h[2])); continue
        m=re.match(r"<(f\w+)\.(\d+)\w?,([^>]*)>\s+(.*)",r)
        if not m or "P" not in m[3]: continue
        pg,n,raw=m[1],int(m[2]),m[4]; t=re.sub(r"<!.*?>","",raw)
        for _ in range(3): t=re.sub(r"\[([^\]:\[]*):[^\]\[]*\]",r"\1",t)
        top="<%>" in t or pg not in P or end; end="<$>" in t; t=re.sub(r"<[%$]>","",t)
        if not comma: t=t.replace(",","")
        seg=[[w for w in re.split(r"[.,]",s) if w] for s in re.split(r"<->|<~>",t)]
        w=[x for s in seg for x in s]; brk=[i for i in range(0)]; c=0; gaps=set()
        for s in seg[:-1]: c+=len(s); gaps.add(c-1)
        if w: P.setdefault(pg,[]).append(dict(n=n,top=top,last=end,raw=w,w=[tuple(tok.findall(x)) for x in w],gaps=gaps))
    return P,H
if __name__=="__main__":
    P,H=read(); I,_=read("IT"); R,_=read("RF")
    for p,L in P.items():
        for l in L:
            if any("@" in x for x in l["raw"]):
                g=lambda Q:next((x["raw"] for x in Q.get(p,[]) if x["n"]==l["n"]),[])
                for j,x in enumerate(l["raw"]):
                    if "@" in x:
                        k=round(j*len(g(I))/len(l["raw"])); k2=round(j*len(g(R))/len(l["raw"])); print(p,l["n"],"TOP" if l["top"] else "",j,x,"| IT",".".join(g(I)[max(0,k-1):k+2]),"| RF",".".join(g(R)[max(0,k2-1):k2+2]))
