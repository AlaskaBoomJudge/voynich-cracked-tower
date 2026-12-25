"""line ends, reach, order inside the line, one-to-one dressed books. Exact chance likeness inside groups; errors by resampling pages (books: 300-word pieces)."""
import sys; sys.argv=["x"]
from process import *; from mp import dress,D
R0="PROJECT/"
def source(e):
    out=[]
    for hand in "23":
        head={}; par=0; line=0; want=False
        for l in open(R0+{"ZL":"data/raw/zl/ZL3b-n.txt","IT":"replication/IT2a-n.txt"}[e],encoding="latin-1"):
            if l[0]!="<": continue
            tag,rest=l[1:].split(">",1)
            if "." not in tag: head=dict(re.findall(r"\$(\w)=(\w)",rest)); page_=tag; par+=1; continue
            if "," not in tag or tag.split(",")[1][1]!="P" or head.get("H")!=hand or head.get("L")=="A": continue
            line+=1; mark=tag.split(",")[1][0]
            if mark in "@*" or "<%>" in rest: par+=1; firstline=line
            t=rest.replace("<->"," | "); t=re.sub(r"<.*?>","",t); t=re.sub(r"\[([^:\]]*):[^\]]*\]",r"\1",t); t=re.sub(r"@\d+;","*",t); t=re.sub(r"[{}']","",t); piece=0
            for w in re.split(r"[.,\s]+",t.strip()):
                if w=="|" or not re.fullmatch("[a-z]+",w): piece+=1; continue
                for a,b in(("cth","T"),("ckh","K"),("cph","P"),("cfh","F"),("ch","C"),("sh","S")): w=w.replace(a,b)
                out.append((w,page_+hand,line,piece,par,line==firstline))
            if "<$>" in rest: par+=1; firstline=line+1
    return out
def like_(X,g,a,b):
    gi=np.unique(g,return_inverse=True)[1]; n=np.bincount(gi).astype(float); d=np.zeros(len(a)); ga,gb=gi[a],gi[b]; s=ga==gb
    for v in X:
        C=np.zeros((len(n),v.max()+1)); np.add.at(C,(gi,v),1); same=(v[a]==v[b]); e=(C[ga]*C[gb]).sum(1)/(n[ga]*n[gb]); m=s&(n[ga]>1); e[m]=(C[ga[m]]*(C[ga[m]]-1)).sum(1)/(n[ga[m]]*(n[ga[m]]-1)); e[s&~m]=np.nan; d+=same-e
    return 100*d/len(X)
def boot(sets,pg,n=400):
    """sets: list of lists of (diff,a); mean over the inner list; returns values and resamples (same pages for all)"""
    r=np.random.default_rng(4); N=pg.max()+1; w=np.stack([np.bincount(r.integers(0,N,N),minlength=N) for _ in range(n)]+[np.ones(N,int)]); o=[]
    for S_ in sets:
        q=[]
        for d,a in S_: k=~np.isnan(d); s=np.bincount(pg[a][k],d[k],N); c=np.bincount(pg[a][k],minlength=N); q.append((w@s)/np.maximum(w@c,1))
        o.append(np.mean(q,0))
    return [x[-1] for x in o],[x[:-1] for x in o]
def lineends(name,L,src):
    s=M(L,VF); n=s.n; src=src[:n]; pg=np.unique([x[1] for x in src],return_inverse=True)[1]; li=np.array([x[2] for x in src]); pa=np.array([x[4] for x in src]); fst=np.array([x[5] for x in src]); I=np.arange(n)
    ll=np.array([len(x) for x in L for _ in x]); g0=(I//250)*16+np.minimum(s.col,3)*4+np.minimum(ll-1-s.col,3)
    for nm,g in(("project's luck",g0),("first lines of paragraphs kept apart",g0*2+fst)):
        S_=[]
        for c in(lambda a,b:s.ln[a]==s.ln[b],lambda a,b:s.ln[b]-s.ln[a]==1,lambda a,b:(li[b]-li[a]==1)&(pa[a]==pa[b]),lambda a,b:(li[b]-li[a]==1)&(pa[a]!=pa[b])&(pg[a]==pg[b])):
            q=[]
            for k in(2,3,4): a=I[:-k]; m=c(a,a+k); a=a[m]; q.append((like_(s.X,g,a,a+k),a))
            S_.append(q)
        v,b=boot(S_,pg); f=lambda i:f"{v[i]/v[0]:.2f} ({np.percentile(b[i]/b[0],5):.2f}-{np.percentile(b[i]/b[0],95):.2f})"
        print(f"{name:14s} {nm:37s} inside {v[0]:.2f} | their line ends {v[1]:.2f} | true line end, same paragraph {v[2]:.2f} | paragraph end {v[3]:.2f} || kept: theirs {f(1)}, true {f(2)}",flush=True)
def reach(name,L):
    s=M(L,VF); n=s.n; I=np.arange(n); g=(I//1000)*3+s.pos; o=[]
    for x,y in((1,1),(2,2),(3,5),(6,10),(11,20),(21,40),(41,80)): o.append(np.mean([np.nanmean(like_(s.X,g,I[:-k],I[:-k]+k)) for k in range(x,y+1)]))
    p=[];q=[]; g2=(I//250)*3+s.pos; far=lambda:None
    pc=I//300; se=[]
    for k in(1,2,3):
        a=I[:-k][s.ln[:-k]==s.ln[k:]]; d=like_(s.X,g2,a,a+k); v,b=boot([[(d,a)]],pc); p.append(f"{v[0]:.2f}±{b[0].std():.2f}")
        a=a[(s.pos[a]==1)&(s.pos[a+k]==1)]; d=like_(s.X,np.where(s.pos==1,s.ln,-1-s.ln),a,a+k); q.append(f"{np.nanmean(d):.2f}")
    print(f"{name:24s} luck over 1000 words, apart 1,2,3-5,6-10,11-20,21-40,41-80: "+" ".join(f"{x:5.2f}" for x in o)+" | luck over 250 words, 1,2,3 apart: "+" ".join(p)+" | against own line in random order: "+" ".join(q),flush=True)
if __name__=="__main__":
    for e in("ZL","IT"):
        s=source(e); L=VO[e,"23"]; W=fl(L); print(e,"words match source:",len(s),len(W),[x[0] for x in s][:len(W)]==W); lineends("VOYNICH "+e,L,s)
        if e=="ZL":
            for kind,b in(("memory",.28),("process",.6)):
                for sd in(11,12,13): lineends(f"{kind} {sd}",maker(L,kind,b,sd),s)
    for e,h in VO: reach(f"VOYNICH {e} {h}",VO[e,h])
    for sd in(11,12): reach(f"memory fake {sd}",maker(V,"memory",.28,sd)); 
    reach("no memory",D["LA"]["ZL0"])
    for n in D["B"]: reach("dressed 1:1 "+n,dress(D["B"][n],1,61))
