import re,os
ROOT=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),"..",".."))
F={"ZL":ROOT+"/data/raw/zl/ZL3b-n.txt","IT":ROOT+"/replication/IT2a-n.txt"}
def clean(s,comma):
    s=re.sub(r"<!.*?>","",s); s=re.sub(r"\[([^:\]]*):[^\]]*\]",r"\1",s); s=re.sub(r"<->|<~>",".",s); s=re.sub(r"<[^>]*>|[{}']","",s)
    s=re.sub(r"@\d+;?","*",s); s=s.replace(",","." if comma else "")
    for a,b in(("ch","C"),("sh","S"),("cth","T"),("ckh","K"),("cph","P"),("cfh","F")): s=s.replace(a,b)
    return [x for x in re.split(r"[.\s]+",s) if x]
def load(src="ZL",comma=True):
    """pages: dict(name,H,L,I,sheet,loci=[(type,words,start,end,cut)])"""
    out=[];p=None
    for l in open(F[src],encoding="utf8",errors="replace"):
        m=re.match(r"<(f\w+)>\s*<!(.*?)>",l)
        if m:
            g=lambda k:(re.search(r"\$%s=(\S)"%k,m[2]) or [0,"0"])[1]
            p=dict(name=m[1],H=g("H"),L=g("L"),I=g("I"),sheet=g("Q")+g("B"),loci=[]); out.append(p); continue
        m=re.match(r"<f\w+\.\w+,(.)(\w\w)>\s*(.*)",l)
        if m and p is not None:
            w=clean(m[3],comma)
            if w: p["loci"].append((m[2],w,"<%>" in m[3],"<$>" in m[3],"<->" in m[3],m[1]))
    return out
def paragraphs(p):
    o=[];c=None
    for t,w,b,e,cut,f in p["loci"]:
        if t[0]!="P": continue
        if b or c is None: c=[];o.append(c)
        c.append((w,cut))
        if e: c=None
    return o
if __name__=="__main__":
    import collections
    for s in F:
        P=load(s); print(s,len(P))
        d=collections.defaultdict(lambda:[0,0,0,set()])
        for p in P:
            q=paragraphs(p); k=(p["H"],p["L"],p["I"]); x=d[k]; n=sum(len(w) for a in q for w,_ in a)
            if n: x[0]+=1;x[1]+=n;x[2]+=len(q);x[3].add(p["sheet"])
        for k in sorted(d): print(k,d[k][:3],len(d[k][3]))
