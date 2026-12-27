"""Own builder, written from the raw files. python cleancore/attack/build.py compares it with core.py, word by word, and prints 5 pages for reading by eye"""
import re,json,sys; from collections import Counter,defaultdict
RAW={"ZL":"data/raw/zl/ZL3b-n.txt","IT":"replication/IT2a-n.txt"}; S={}
for s in json.load(open("oneline/sheets.json",encoding="utf8")):
    g={"A-plants":"A plants","A-jars":"A jars","B-plants":"B plants","B-bathing":"B bathing","B-stars":"B stars"}.get(s["g"])
    if g: S.update({p:(s["k"],g,s["fol"]) for p in s["pages"]})
def split(body):
    """scan sign by sign. -> list of (raw word, sep before, sep after); separators . , | (drawing) ~ (column gap) and ^ $ for the ends"""
    b=re.sub(r"<!.*?>","",body); b=re.sub(r"<[%$]>|<@H=\d>","",b).replace("<->","|").replace("<~>","~").strip(); o=[]; cur="";left="^";dep=0
    for c in b:
        dep+=c=="["; dep-=c=="]"
        if c in ".,|~" and not dep:
            if cur: o.append([cur,left,c]);cur="";left=c
            else: left=c if left in".," else left
        elif not c.isspace(): cur+=c
    if cur: o.append([cur,left,"$"])
    elif o: o[-1][2]="$"
    return o
def load(which="ZL"):
    T=[];pg=None;prevend=True;n=0
    for r in open(RAW[which],encoding="utf8",errors="replace"):
        h=re.match(r"<(f\w+)>\s+<!",r)
        if h: pg=h[1];prevend=True;n=0;continue
        m=re.match(r"<(f\w+)\.(\w+),(.)(\w\w)>\s*(.*)",r.strip())
        if not m or m[1] not in S or m[4] not in("P0","P1","Pb"): continue
        sh,b,fol=S[pg]; first="<%>" in m[5] or prevend; prevend="<$>" in m[5]; W=split(m[5])
        for i,(w,l,e) in enumerate(W):
            why=("T" if first else "")+("F" if i==0 else "")+("L" if i==len(W)-1 else "")+("D" if l in"|~" or e in"|~" else "")+("U" if re.search(r"[^a-z{}']",w) else "")
            c=re.sub(r"\[([^:\]]*):[^\]]*\]",r"\1",w); c=re.sub("[{}']","",c); c=c if re.fullmatch("[a-z]+",c) else "?"
            T.append(dict(b=b,s=sh,leaf=fol.index(int(re.match(r"f(\d+)",pg)[1])),side=re.search("[rv]",pg)[0],p=pg,l=n,i=i,N=len(W),w=c,raw=w,why=why,comma=","==l or e==",",end="<$>" in m[5],loc=m[2]))
        n+=1
    return T
if __name__=="__main__":
    sys.path.insert(0,"cleancore"); import core
    for f in RAW:
        A=load(f);B=core.load(f); a=defaultdict(list);b=defaultdict(list); [a[t["p"],t["l"]].append(t) for t in A];[b[t["p"],t["l"]].append(t) for t in B]
        print(f,"mine",len(A),sum(not t["why"] for t in A),"theirs",len(B),sum(not t["why"] for t in B),"lines",len(a),len(b)); d=0
        for k in sorted(set(a)|set(b)):
            x=[(t["w"],"".join(sorted(t["why"]))) for t in a.get(k,[])];y=[(t["w"],"".join(sorted(t["why"]))) for t in b.get(k,[])]
            if x!=y: d+=1; print("  differs",k,[i for i in x if i not in y][:6],"| theirs",[i for i in y if i not in x][:6]) if d<=14 else 0
        print("  lines that differ:",d)
        # gaps: any theirs-core neighbors with a cut word, drawing or line change between them in the raw?
        print("  core pairs whose raw separator is not . or ,:",sum(1 for x in b.values() for u,v in zip(x,x[1:]) if not u["why"] and not v["why"] and v["i"]-u["i"]!=1))
    if "show" in sys.argv:
        B=core.load("ZL"); raw=open(RAW["ZL"],encoding="utf8").read().splitlines()
        for p in("f1r","f34r","f78v","f88r","f105v"):
            L=defaultdict(list);[L[t["l"]].append(t) for t in B if t["p"]==p]; R=[r for r in raw if re.match(rf"<{p}\.",r) and re.search(r",.(P0|P1|Pb)>",r)]; print("\n",p,len(L),len(R))
            for (l,t),r in list(zip(L.items(),R))[:12]: print(re.sub(r"\s+"," ",r)[:150]);print("      CORE:"," ".join(x["w"] if not x["why"] else "_" for x in t))
