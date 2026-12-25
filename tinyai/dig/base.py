"""Loads everything; lines the ZL loci, doubts, drawing gaps and the IT2a reading up with surprise.json; removes the dull reasons."""
import json,re,sys,numpy as np
from collections import Counter,defaultdict
j=json.load(open("tinyai/zl.json")); PG=j["PG"]; meta=j["meta"]; R=json.load(open("tinyai/surprise.json"))
UN=str.maketrans({"C":"ch","S":"sh","T":"cth","K":"ckh","P":"cph","F":"cfh"}); un=lambda w:w.translate(UN)
def join(w): return w.replace("cth","T").replace("ckh","K").replace("cph","P").replace("cfh","F").replace("ch","C").replace("sh","S")
def loci(f):
    out=defaultdict(list)
    for l in open(f,encoding="latin-1"):
        m=re.match(r"<(f\w+)\.(\w+),(.)(\w)(\w?)>\s*(.*)",l)
        if m and m[4]=="P": out[m[1]].append((m[2],m[6]))
    return out
def words(t):
    """word list with: doubt (alternative, rare sign, ligature mark), comma before/after, drawing gap before/after"""
    t=re.sub(r"<->","|",t); t=re.sub(r"<[^>]*>","",t); t=t.replace(" ","")
    toks=[];cur="";sep=""
    dep=0
    for c in t+".":
        if c in "[{": dep+=1
        if c in "]}": dep-=1
        if c in ".,|" and not dep:
            if cur: toks.append([cur,sep,c]); cur=""; sep=c
            else: sep="|" if "|" in (sep,c) else c
        else: cur+=c
    r=[]
    for raw,a,b in toks:
        w=raw; 
        while "[" in w:
            k=re.sub(r"\[([^:\[\]]*):[^\[\]]*\]",r"\1",w)
            if k==w: break
            w=k
        w=re.sub(r"@\d+;?","?",w).replace("{","").replace("}","").replace("'",""); r.append((join(w),raw,a,b))
    return r
ZL=loci("data/raw/zl/ZL3b-n.txt"); IT=loci("replication/IT2a-n.txt")
sheet=lambda n:(meta[n].get("Q"),meta[n].get("B"))
def itline(n,loc): return " ".join(w for w,*_ in words(dict(IT.get(n,[])).get(loc,"")))
# --- words table
D=[]; miss=0; locof={}
for n,L in PG:
    Z=[(loc,words(t)) for loc,t in ZL[n]]; Z=[z for z in Z if z[1]]; k=0; last={i:len(l)-1 for i,(l,_,_) in enumerate(L)}; seen=0; wl=[]
    for i,(l,t,e) in enumerate(L):
        hit=None
        for q in range(k,len(Z)):
            if "".join(x[0] for x in Z[q][1])=="".join(l): hit=q; break
        if hit is None: miss+=1; wl.append(None); locof[n,i]=None
        else: k=hit+1; wl.append(Z[hit][1] if len(Z[hit][1])==len(l) else None); locof[n,i]=Z[hit][0]
    for i,q,w,b in R[n]:
        z=wl[i][q] if wl[i] else None
        D.append(dict(n=n,i=i,q=q,w=w,b=b,m=sum(b)/len(b),L=meta[n].get("L") or "U",I=meta[n]["I"],H=meta[n].get("H") or "U",top=bool(L[i][1]),pend=bool(L[i][2]),nl=len(L[i][0]),last=q==last[i],seen=seen,raw=z and z[1],
            comma=bool(z and ("," in z[2:4])),gapb=bool(z and z[2]=="|"),gapa=bool(z and z[3]=="|" and q!=last[i]),
            odd=any(c in "?hcgxbjuzv" for c in w),alt=bool(z and re.search(r"[\[{@?]",z[1])),ali=z is not None)); seen+=1
if __name__=="__main__":
    print("words",len(D),"lines not matched",miss,"words aligned",sum(d["ali"] for d in D)," comma",sum(d["comma"] for d in D),"gap before",sum(d["gapb"] for d in D),"odd sign",sum(d["odd"] for d in D),"alt",sum(d["alt"] for d in D))
# rarity elsewhere: same word on other sheets
cs=defaultdict(Counter); ca=Counter()
for d in D: d["sh"]=sheet(d["n"]); cs[d["sh"]][d["w"]]+=1; ca[d["w"]]+=1
for d in D: d["els"]=ca[d["w"]]-cs[d["sh"]][d["w"]]
def dum(D,f,least=40):
    v=[f(d) for d in D]; c=Counter(v); K=[k for k,m in c.most_common()[1:] if m>=least]; ix={k:i for i,k in enumerate(K)}; X=np.zeros((len(D),len(K)))
    for r,k in enumerate(v):
        if k in ix: X[r,ix[k]]=1
    return X
place=lambda d:"only" if d["nl"]==1 else "last" if d["last"] else "first" if d["q"]==0 else "second" if d["q"]==1 else "last-1" if d["q"]==d["nl"]-2 else "mid"
F={ "word length":lambda d:min(len(d["w"]),10),"rare or doubtful sign":lambda d:(d["odd"],d["alt"]),"doubtful space":lambda d:d["comma"],"style":lambda d:d["L"],"scribe and picture kind":lambda d:(d["H"],d["I"]),
    "place in line":lambda d:(place(d),d["L"]),"paragraph top":lambda d:(d["top"],place(d)),"next to a drawing gap":lambda d:(d["gapb"],d["gapa"]),"words read on page":lambda d:min(int(np.log2(d["seen"]+1)),8),"paragraph end line":lambda d:(d["pend"],d["last"])}
y=np.array([d["m"] for d in D]); pid=np.unique([d["n"] for d in D],return_inverse=True)[1]
def fit(X,y): X=np.c_[np.ones(len(X)),X]; return y-X@np.linalg.lstsq(X,y,rcond=None)[0]
if __name__=="__main__":
    X=np.zeros((len(D),0))
    for k,f in F.items(): X=np.c_[X,dum(D,f)]; r=fit(X,y); print(f"{k:26s} explained so far {100*(1-r.var()/y.var()):5.1f}%   alone {100*(1-fit(dum(D,f),y).var()/y.var()):5.1f}%")
    r=fit(np.c_[X,dum(D,lambda d:min(int(np.log2(d['els']+1)),9))],y); print(f"+ how often the word is used elsewhere {100*(1-r.var()/y.var()):.1f}%")
XD=np.concatenate([dum(D,f) for f in F.values()],1); XR=np.c_[XD,dum(D,lambda d:min(int(np.log2(d['els']+1)),9))]
r1=fit(XD,y); r2=fit(XR,y)      # r1: dull reasons out. r2: also how rare the word is elsewhere
