"""Real dated manuscripts with physical line positions and a line-by-line transcription. Same score. Word widths come from the letters only."""
import re,os,zipfile,glob,unicodedata,sys
import numpy as np
from voy import R
B=os.path.join(R,"data/raw/scribal/")
def pts(s): return np.array([list(map(float,a)) for a in re.findall(r"(-?[\d.]+)[, ](-?[\d.]+)",s)])
def unesc(s): return s.replace("&amp;","&").replace("&lt;","<").replace("&gt;",">").replace("&quot;",'"').replace("&apos;","'").strip()
def page_xml(t,col=lambda s:s):
    if "<alto" in t[:400]:
        out=[]
        for b in re.findall(r"<TextBlock.*?</TextBlock>",t,re.S):
            L=[]
            for l in re.findall(r"<TextLine.*?</TextLine>",b,re.S):
                bl=re.search(r'BASELINE="([^"]*)"',l); c=" ".join(re.findall(r'CONTENT="([^"]*)"',l))
                if bl and c.strip(): q=pts(bl[1]); L.append((q[:,0].min(),q[:,0].max(),q[:,1].mean(),unesc(c)))
            out.append(L)
        return out
    out=[]
    for b in re.findall(r"<TextRegion.*?</TextRegion>",t,re.S):
        L=[]
        for l in re.findall(r"<TextLine.*?</TextLine>",b,re.S):
            bl=re.search(r'<Baseline points="([^"]*)"',l); c=re.findall(r"<Unicode>(.*?)</Unicode>",l,re.S)
            if bl and c and c[-1].strip(): q=pts(bl[1]); L.append((q[:,0].min(),q[:,0].max(),q[:,1].mean(),unesc(c[-1])))
        out.append(L)
    return out
def tei(t):
    z={}
    for m in re.finditer(r'<zone points="([^"]*)" rendition="Line"[^>]*xml:id="([^"]*)"',t): z[m[2]]=pts(m[1])
    body=t[t.find("<text"):]; D={}
    for m in re.finditer(r"<lb[^>]*facs=['\"]#([^'\"]*)['\"][^>]*/>(.*?)(?=<lb|<pb|</p>|</ab>|</div>)",body,re.S):
        s=unesc(re.sub(r"<[^>]*>","",m[2]))
        if m[1] in z and s: q=z[m[1]]; D.setdefault(m[1].rsplit("_tl_",1)[0].rsplit("_l",1)[0],[]).append((q[:,0].min(),q[:,0].max(),q[:,1].mean(),re.sub(r"\s+"," ",s)))
    return D
def raw(name):
    P=[]
    if name=="salamanca":
        for f in sorted(glob.glob(B+"salamanca2709/*.normalized.xml")): P.append((os.path.basename(f),page_xml(open(f,encoding="utf8").read())))
    elif name=="paris412":
        for f in sorted(glob.glob(B+"bnf_fr412/*.xml")): P.append((os.path.basename(f),page_xml(open(f,encoding="utf8").read())))
    elif name=="vienna2875":
        D=tei(open(B+"vienna2875/cod2875.xml",encoding="utf8").read())
        for k,v in D.items(): P.append((k.split("_tr")[0].split("_r")[0],[v]))
    else:
        zf,flt={"vienna4135":("vienna4135/cod4135.zip","/page/"),"kloster48":("klosterneuburg48/cod48.zip","/page/"),"herne3093":("herne_kbr3093/kbr3093.zip","KBR_"),"frederick":("frederick463/a.zip","transcriptions/")}[name]
        z=zipfile.ZipFile(B+zf)
        for n in sorted(z.namelist()):
            if n.endswith(".xml") and flt in n and "MACOSX" not in n: P.append((n.split("/")[-1],page_xml(z.read(n).decode("utf8"))))
    return P
def letters(w): return [c for c in unicodedata.normalize("NFD",w.lower()) if not unicodedata.combining(c)]
def load(name):
    U=[]
    for pg,bl in raw(name):
        for L in bl:
            if len(L)<8: continue
            L=sorted(L,key=lambda a:a[2]); w=np.median([b-a for a,b,_,_ in L])
            U.append((pg,[l for l in L if len(l[3].split())>=1 and l[1]-l[0]>.15*w],w))
    # letter widths from whole lines: ridge, each column scaled to itself
    ch={}; 
    for _,L,w in U:
        for l in L:
            for c in letters(l[3]): ch[c]=ch.get(c,0)+1
    voc=[c for c,n in ch.items() if n>=30]; ix={c:i for i,c in enumerate(voc)}; k=len(voc)
    v=lambda s:np.bincount([ix.get(c,k) for c in letters(s)],minlength=k+1).astype(float)
    X=np.array([v(l[3].strip("¬ ")) for _,L,w in U for l in L if l[1]-l[0]>.8*w]); y=np.array([(l[1]-l[0]) for _,L,w in U for l in L if l[1]-l[0]>.8*w]); g=np.concatenate([[q]*sum(l[1]-l[0]>.8*w for l in L) for q,(_,L,w) in enumerate(U)])
    f=np.ones(len(U)); m0=y.sum()/X.sum()
    prior=np.full(k+1,m0)
    for c,m in (("i",.55),("l",.6),("j",.6),(".",.6),(",",.5),("m",1.5),("w",1.4),("t",.75),("r",.8),(":",.5),("ı",.55),("f",.75),("ſ",.65)):
        if c in ix: prior[ix[c]]*=m
    for _ in range(4):
        fy=y/f[g]; lam=200.; b=prior+np.linalg.solve(X.T@X+lam*np.eye(k+1),X.T@(fy-X@prior)); b=np.clip(b,.25*prior,2.5*prior); h=X@b
        for q in range(len(U)):
            if (g==q).any(): f[q]=y[g==q].sum()/h[g==q].sum()
    nat=lambda s:float(v(s)@b); r=np.corrcoef(y/f[g],h)[0,1]; pages=[]; ws=[]
    att={}
    for _,L,_ in U:
        for l in L:
            t=l[3].split()
            for x in t[1:-1]: att[x.lower()]=att.get(x.lower(),0)+1
    marked=0
    for q,(pg,L,w) in enumerate(U):
        o=[]
        mR=np.median([l[1] for l in L])
        for i,l in enumerate(L):
            t=l[3].split(); first=t[0]; hy=l[3].rstrip()[-1:] in "¬-=⸗"; marked+=hy
            nx=L[i+1][3].split()[0].lower() if i+1<len(L) else ""; la=t[-1].lower().strip("¬-=⸗")
            sp=hy or ((la+nx) in att and (la not in att or nx not in att))
            o.append(dict(L=l[0],R=l[1],C=f[q]*nat(l[3].strip("¬ ")),W=f[q]*nat(first),nat=[f[q]*nat(x) for x in t],words=t,end=l[1]<mR-.15*w or i==len(L)-1,draw=False,ok=True,split=sp)); ws+=o[-1]["nat"]
        pages.append(dict(page=pg+"#%d"%q,sheet=pg,lines=o))
    return pages,dict(med=float(np.median(ws)),r=r,lines=sum(len(p["lines"]) for p in pages),cols=len(pages),marked=marked,wl=float(np.mean([len(d["words"]) for p in pages for d in p["lines"]])))
NAMES=["salamanca","paris412","vienna4135","kloster48","vienna2875","herne3093","frederick"]
if __name__=="__main__":
    import score
    for n in NAMES:
        pg,i=load(n); S=np.array([(P,N) for x in pg for _,P,N in score.slack(x,i["med"])])
        print(n,{k:round(v,2) if isinstance(v,float) else v for k,v in i.items()},"usable",len(S),"P sd %.2f N sd %.2f r(P,N) %.2f (word widths)"%(S[:,0].std(),S[:,1].std(),np.corrcoef(S.T)[0,1]),"line width sd/median",round(np.std([ (d["R"]-d["L"])/np.median([e["R"]-e["L"] for e in x["lines"]]) for x in pg for d in x["lines"] if not d["end"]]),3),"| split judged",round(np.mean([d["split"] for x in pg for d in x["lines"]]),3),pg[0]["lines"][3]["words"],flush=True)
