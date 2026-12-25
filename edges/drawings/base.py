"""Reader, stripping rule and score for the drawing-gap test. Rules: PROTOCOL.md"""
import re,os,csv
import numpy as np
from collections import defaultdict,Counter
H=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.join(H,"..","..")
FILES={"ZL":"data/raw/zl/ZL3b-n.txt","IT":"replication/IT2a-n.txt"}
def units(w):
    for a,b in(("cth","T"),("ckh","K"),("cph","P"),("cfh","F"),("ch","C"),("sh","S")): w=w.replace(a,b)
    return w
def read(src,comma=True):
    """list of rows: page, sheet, scribe, para id, top line?, words (None = unreadable), sep[i] between word i and i+1: '.' ',' or '|'"""
    R=[];pg=None;par=0
    for l in open(os.path.join(ROOT,FILES[src]),encoding="utf8",errors="replace"):
        l=l.rstrip("\n")
        if m:=re.match(r"<(f\w+)>\s*<!(.*)>",l):
            g=lambda k:(re.search(r"\$%s=(\S)"%k,m[2]) or [0,"?"])[1]
            pg=m[1];h=g("H");sh=g("Q")+g("B");par+=1;continue
        m=re.match(r"<f\w+\.\w+,(.)P(.)>\s*(.*)",l)
        if not m: continue
        s=m[3]; loc=re.match(r"<f\w+\.(\w+)",l)[1]
        if m[1] in "@*" or "<%>" in s: par+=1
        top="<%>" in s
        s=re.sub(r"\[([^:\]]*):[^\]]*\]",r"\1",s); s=re.sub(r"[.,]*<->[.,]*","|",s); s=re.sub(r"<[^>]*>|[{}'\s]","",s)
        if not comma: s=s.replace(",","")
        p=re.split(r"([.,|]+)",s); w=[];sep=[]
        for i in range(0,len(p),2):
            if p[i]=="": continue
            if w: sep.append("|" if "|" in pend else ("," if "," in pend else "."))
            w.append(units(p[i]) if not re.search(r"[?@*!]",p[i]) else None); pend=""
            if i+1<len(p): pend=p[i+1]
        if len(w)>0: R.append(dict(loc=loc,page=pg,sheet=sh,h=h,par=par,top=top,w=w,sep=sep))
    return R
def split(w):
    """(added front sign(s), core): qo-, o-, y- anywhere; d- before a, ch, sh; s- before ch, sh. One layer, something must remain."""
    if w[:2]=="qo" and len(w)>2: return "qo",w[2:]
    if w[0] in "oy" and len(w)>1: return w[0],w[1:]
    if w[0]=="d" and w[1:2] in("a","C","S"): return "d",w[1:]
    if w[0]=="s" and w[1:2] in("C","S"): return "s",w[1:]
    return "",w
def endcore(w): return w[:-1] if len(w)>1 and w[-1]=="y" and w[-2] in "rls" else w
def pairs(R):
    """kinds: 'o' ordinary, 'g' over a drawing, 'e' line end inside a paragraph. returns columns"""
    P=[]
    for r,x in enumerate(R):
        n=len(x["w"])
        for i in range(n-1):
            if x["w"][i] and x["w"][i+1]: P.append((x["page"],x["sheet"],x["h"],"g" if x["sep"][i]=="|" else "o",x["sep"][i],min(i,4),min(n-2-i,4),x["top"],x["w"][i],x["w"][i+1],r,i))
        if r+1<len(R) and R[r+1]["par"]==x["par"] and x["w"][-1] and R[r+1]["w"][0]: P.append((x["page"],x["sheet"],x["h"],"e","e",0,0,x["top"],x["w"][-1],R[r+1]["w"][0],r,n-1))
    return P
VO=(lambda w:endcore(w)[-1],lambda w:split(w)[1][0]); RAW=(lambda w:w[-1],lambda w:w[0])
def excess(P,fn,train=None):
    """per pair: tie score of the true pair minus the mean over other pairs of its kind on its page. Table learnt from ordinary spaces of other sheets."""
    c=lambda v:np.unique(v,return_inverse=True)[1]
    A=c([fn[0](p[8]) for p in P]);B=c([fn[1](p[9]) for p in P]);S=c([p[1] for p in P]);K=np.array([p[3] for p in P]);G=c([p[0]+"/"+p[3] for p in P])
    tr=(K=="o") if train is None else train
    na,nb=A.max()+1,B.max()+1; f=np.random.default_rng(0).permutation(S.max()+1)%6; F=f[S]; E=np.full(len(P),np.nan)
    order=np.argsort(G,kind="stable"); cut=np.flatnonzero(np.diff(G[order]))+1
    T=[]
    for k in range(6):
        t=tr&(F!=k); N=np.bincount(A[t]*nb+B[t],minlength=na*nb).reshape(na,nb).astype(float); q=(N.sum(0)+.5);q/=q.sum()
        T.append(np.log2((N+40*q)/(N.sum(1,keepdims=True)+40)/q))
    for ix in np.split(order,cut):
        n=len(ix)
        if n<2: continue
        a,b=A[ix],B[ix]; M=T[F[ix[0]]][a][:,b]; d=M.diagonal(); E[ix]=d-(M.sum(1)-d)/(n-1)
    return E
def summary(P,E,groups,boot=0,seed=0,pos=True):
    """for each scribe group: mean excess at drawings, at ordinary spaces of the same pages with place matched, at line ends, and the carry share"""
    K=np.array([p[3] for p in P]);Hh=np.array([p[2] for p in P]);S=np.array([p[1] for p in P]);pg=np.array([p[0] for p in P]);ST=np.array([p[5]*5+p[6]+25*bool(p[7]) for p in P]) if pos else np.zeros(len(P),int)
    ok=~np.isnan(E);o={}
    for g in groups:
        m=ok&np.isin(Hh,list(g)); gp=np.unique(pg[m&(K=="g")]); m&=np.isin(pg,gp); gi=np.flatnonzero(m&(K=="g"));oi=np.flatnonzero(m&(K=="o"));ei=np.flatnonzero(m&(K=="e"))
        u,s=np.unique(S,return_inverse=True)
        def calc(w):
            wg=w[gi]; cg=np.bincount(ST[gi],wg,50); co=np.bincount(ST[oi],w[oi],50); so=np.bincount(ST[oi],w[oi]*E[oi],50); use=(co>0)&(cg>0)
            eo=(so[use]/co[use]*cg[use]).sum()/cg[use].sum() if use.any() else np.nan
            eg=(wg*E[gi]).sum()/wg.sum(); ee=(w[ei]*E[ei]).sum()/max(w[ei].sum(),1e-9); return eg,eo,ee,eg/eo,ee/eo
        r=calc(np.ones(len(P)))
        if boot:
            rg=np.random.default_rng(seed); us=np.unique(s[gi]); B=[]
            for _ in range(boot):
                c=np.bincount(rg.choice(us,len(us)),minlength=len(u)); 
                if c[s[gi]].sum(): B.append(calc(c[s].astype(float)))
            o[g]=(len(gi),r,np.nanpercentile(B,[2.5,97.5],axis=0),len(us))
        else: o[g]=(len(gi),r)
    return o
