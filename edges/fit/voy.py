"""Voynich lines: transcription (ZL or IT) joined to the word rectangles. No next-word score is computed here."""
import re,gzip,json,os,difflib
import numpy as np
from collections import defaultdict,Counter
H=os.path.dirname(os.path.abspath(__file__)); R=os.path.join(H,"..","..")
SRC={"ZL":"data/raw/zl/ZL3b-n.txt","IT":"replication/IT2a-n.txt"}
GL=re.compile(r"cth|ckh|cph|cfh|ch|sh|iin|in|[a-z]|\?")
def glyphs(w): return GL.findall(w)
def lines(code):
    """page -> list of dict(words, beg, end, draw, kind)"""
    P={};meta={}
    for l in open(os.path.join(R,SRC[code]),encoding="latin1"):
        l=l.rstrip("\n")
        if m:=re.match(r"<(f\w+)>\s*<!(.*)>",l):
            pg=m[1]; P[pg]=[]; meta[pg]={k:v for k,v in re.findall(r"\$(\w)=(\S+?)(?=[\s>]|$)",m[2])}; continue
        m=re.match(r"<(f\w+)\.(\w+),(.)(\w)(.)[^>]*>\s*(.*)",l)
        if not m or m[4]!="P": continue
        s=m[6]; d=dict(locus=m[2],beg="<%>" in s,end="<$>" in s,draw="<->" in s,sub=m[5],newpos=m[3])
        s=re.sub(r"\[([^:\]]*):[^\]]*\]",r"\1",s); s=re.sub(r"<!.*?>","",s); s=s.replace("<->","."); s=re.sub(r"<[^>]*>|[{}']","",s)
        s=re.sub(r"@\d+;","?",s).lower(); w=[re.sub(r"[^a-z?]","",x) for x in re.split(r"[.,\s]+",s)]; d["words"]=[x for x in w if x]
        if d["words"]: P[m[1]].append(d)
    return P,meta
def boxlines():
    B=json.load(gzip.open(os.path.join(R,"interruptions/boxes.json.gz"))); O={}
    for p,b in B.items():
        L=[]
        for r in b:
            if r[3]<=0: continue
            if L and r[1]>L[-1][-1][1]+L[-1][-1][3]*.5 and abs(r[2]+r[4]/2-(L[-1][-1][2]+L[-1][-1][4]/2))<18: L[-1].append(r)
            else: L.append([r])
        O[p]=L
    return O
def match(T,B):
    """monotone alignment of transcription lines to rectangle lines by spelling"""
    n,m=len(T),len(B); a=["".join(t["words"]) for t in T]; b=["".join(r[0] for r in l) for l in B]
    S=np.zeros((n,m))
    for i in range(n):
        for j in range(m):
            if min(len(a[i]),len(b[j]))*2.2<max(len(a[i]),len(b[j])): continue
            S[i,j]=difflib.SequenceMatcher(None,a[i],b[j],autojunk=False).ratio()
    S[S<.6]=-1; D=np.zeros((n+1,m+1))
    for i in range(1,n+1):
        for j in range(1,m+1): D[i,j]=max(D[i-1,j],D[i,j-1],D[i-1,j-1]+S[i-1,j-1])
    i,j=n,m; M={}
    while i and j:
        if D[i,j]==D[i-1,j]: i-=1
        elif D[i,j]==D[i,j-1]: j-=1
        else: M[i-1]=j-1; i-=1;j-=1
    return M
def sheet(p):
    n=int(re.match(r"f(\d+)",p)[1]); return n
def sheetmap(meta):
    """physical sheet = quire + bifolio number if given, else leaf"""
    return {p:(m.get("Q","?")+m["B"]) if "B" in m else "leaf%d"%sheet(p) for p,m in meta.items()}
def widthmodel(BL,pages):
    """expected width of a spelling from rectangles: ridge on signs + shrunken word average, page scale removed"""
    V=[(p,r[0],r[3]) for p in pages if p in BL for l in BL[p] for r in l if 3<r[3]<200]
    vocab=sorted({g for _,w,_ in V for g in glyphs(w)}); ix={g:i for i,g in enumerate(vocab)}
    X=np.zeros((len(V),len(vocab)+1)); y=np.array([v[2] for v in V],float); X[:,-1]=1
    for k,(_,w,_) in enumerate(V):
        for g in glyphs(w): X[k,ix[g]]+=1
    f=np.ones(len(V)); pg=np.array([v[0] for v in V])
    for _ in range(4):
        c=np.linalg.solve(X.T@X+3*np.diag([1]*len(vocab)+[0]),X.T@(y/f)); h=X@c
        for p in set(pg): f[pg==p]=(y[pg==p].sum()/h[pg==p].sum())
    res=y/f-h; A=defaultdict(list)
    for v,e in zip(V,res): A[v[1]].append(e)
    adj={w:sum(e)/(len(e)+5) for w,e in A.items()}; mean=np.mean(c[:-1])
    def nat(w): return max(3.,sum(c[ix[g]] if g in ix else mean for g in glyphs(w))+c[-1]+adj.get(w,0))
    return nat,float(res.std()),{p:float(f[pg==p][0]) for p in set(pg)},float(np.corrcoef(y/f,h)[0,1])
def build(code,scribes,sect=None):
    """returns pages: list of dict(page,sheet,lines) ; line: L,R,C,W (natural first word),Wbox,words,end,draw,ok"""
    P,meta=lines(code); BL=boxlines(); sm=sheetmap(meta)
    pages=[p for p in P if meta[p].get("H") in scribes and p in BL and (sect is None or meta[p].get("I") in sect) and P[p]]
    nat,sd,scale,rr=widthmodel(BL,pages); out=[]
    gaps=[b[1]-a[1]-a[3] for p in pages for l in BL[p] for a,b in zip(l,l[1:])]; g=float(np.mean([x for x in gaps if -5<=x<=15]))
    tot=hit=0
    for p in pages:
        M=match(P[p],BL[p]); LL=[]
        for i,t in enumerate(P[p]):
            tot+=1; d=dict(t); d["ok"]=i in M
            nx=P[p][i+1] if i+1<len(P[p]) else None
            d["end"]=t["end"] or nx is None or nx["beg"] or nx["newpos"] in "@*"
            f=scale[p]; d["C"]=f*sum(nat(w) for w in t["words"])+g*(len(t["words"])-1); d["W"]=f*nat(t["words"][0]); d["nat"]=[f*nat(w) for w in t["words"]]
            if i in M:
                hit+=1; l=BL[p][M[i]]; d["L"]=l[0][1]; d["R"]=l[-1][1]+l[-1][3]; d["Wbox"]=l[0][3]; d["boxes"]=l
                if l[0][0][:1]!=t["words"][0][:1] and l[0][0][1:3]!=t["words"][0][1:3]: d["ok"]=False
            else: d["L"]=d["R"]=d["Wbox"]=np.nan
            LL.append(d)
        out.append(dict(page=p,sheet=sm[p],lines=LL,scale=scale[p]))
    return out,dict(gap=g,resid=sd,r=rr,lines=tot,matched=hit,med=float(np.median([r[3] for p in pages for l in BL[p] for r in l])),nat=nat)
if __name__=="__main__":
    for code in("ZL","IT"):
        for s,sec in(("3","S"),("3",None),("2",None),("1",None),("23",None)):
            o,i=build(code,s,sec); print(code,s,sec,len(o),"pages",len({x["sheet"] for x in o}),"sheets",{k:(round(v,2) if isinstance(v,float) else v) for k,v in i.items() if k!="nat"},"paragraph ends",sum(d["end"] for x in o for d in x["lines"]),"drawings",sum(d["draw"] for x in o for d in x["lines"]),"ok",sum(d["ok"] for x in o for d in x["lines"]))
