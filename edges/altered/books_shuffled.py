"""AFTER the real-book mark failed, books only: is it word order that fools the score?
Real books poured into the Voynich layout (ZL, scribes 23). A mark Q is planted on words with one frequent opening letter group.
alter: true word order, Q added by the word before (vowel / consonant ending) and by the body's own fondness. choose: Q belongs to the word, neighbours in a page are re-ordered to suit."""
import sys,glob,re
from lib import *
import lib
D0=load("ZL","23"); w0=D0["w"]; N=len(w0); ok=np.array([bool(x) for x in w0]); con=np.zeros(N,bool); con[1:]=(D0["brk"][1:]==0)&(D0["i"][1:]>0)
V=set("aeiouyáéíóúàèìòùäöüœæv")
R=ROOT+"/data/raw/"; fs=sorted(glob.glob(R+"medieval_books/*.txt")+glob.glob(R+"latin_verse/*.txt")+glob.glob(ROOT+"/recut/texts/*_clean.txt")+[x for x in glob.glob(ROOT+"/recut/texts3/*.txt") if "seam" not in x])
def ev(x): return "" if not x else "y" if x[-1] in V else "l"
allr=[]; ci=[]
for f in fs:
    n=re.sub(r"\.txt$","",f.replace("\\","/").split("/")[-1])
    if n in("SOURCE",): continue
    W=[x for x in re.findall(r"[^\W\d_]+",open(f,encoding="utf8",errors="replace").read().lower())]
    if len(W)<ok.sum(): continue
    W=np.array(W[:ok.sum()],object)
    let=np.char.array([x[0] for x in W]); u,c=np.unique(let.astype(str),return_counts=True); o=np.argsort(-c); S=set(); t=0
    for j in o:                      # common first letters up to about a third of words, as o-words in the Voynich
        if t<.33*len(W): S.add(u[j]); t+=c[j]
    rng=np.random.default_rng(len(n)); ty=sorted(set(W)); a=dict(zip(ty,rng.normal(0,1.2,len(ty))))
    def mark(seq):      # returns marked words in layout, altering
        out=np.full(N,"",object); prev=""; j=0
        for i in range(N):
            if not ok[i]: prev=""; continue
            if not con[i]: prev=""
            x=seq[j]; j+=1; e=ev(prev); b={"y":.9,"l":-.9,"":-.3}[e]
            out[i]=("Q"+x) if x[0] in S and rng.random()<1/(1+np.exp(-(a[x]+b))) else x; prev=x
        return out
    def choose(seq):    # Q fixed in the word, page words re-ordered
        m=np.array([("Q"+x) if x[0] in S and rng.random()<1/(1+np.exp(-a[x])) else x for x in seq],object); out=np.full(N,"",object); pg=D0["page"][ok]; pos=np.where(ok)[0]
        for p in dict.fromkeys(pg):
            I=np.where(pg==p)[0]; left=list(m[I][rng.permutation(len(I))]); prev=""
            for i in pos[I]:
                if not con[i] or not ok[i-1]: prev=""
                k=min(6,len(left)); c=left[:k]; e=ev(prev[-1:]) ; wt=[1.0 if x[0]!="Q" else {"y":2.5,"l":.4,"":1}[e] if 1 else 1 for x in c]; wt=[v if (x[0]=="Q" or x[0] not in S) else {"y":.4,"l":2.5,"":1}[e] for v,x in zip(wt,c)]
                r=np.searchsorted(np.cumsum(wt),rng.random()*sum(wt)); r=min(r,k-1); x=left.pop(r); out[i]=x; prev=x
        return out
    def shuf(seq):
        seq=seq.copy(); pg=D0["page"][ok]
        for p in dict.fromkeys(pg): I=np.where(pg==p)[0]; seq[I]=seq[I][rng.permutation(len(I))]
        return seq
    row=[n]
    for kind,o in(("alter",mark(W)),("choose",mark(shuf(W)))):
        D=dict(D0); D["w"]=o
        P=bld(D,S) if 0 else None
        w=o; prev=np.full(N,"",object); prev[1:][con[1:]]=w[:-1][con[1:]]; nxt=np.full(N,"",object); nxt[:-1][con[1:]]=w[1:][con[1:]]
        B=np.array([x[1:] if x[:1]=="Q" else x for x in w],object); E=np.array([ev(x) for x in prev]); En=np.array([ev(x) for x in nxt]); use=np.array([x[:1] in S and x!="" for x in B])&((E!="")|(En!="")); ix=np.where(use)[0]
        C=[D["page"][ix],np.minimum(D["i"][ix],5),np.minimum(D["n"][ix]-1-D["i"][ix],2),D["top"][ix],[b[-1] for b in B[ix]],[min(max(len(b),2),6) for b in B[ix]]]
        P=dict(op=np.array([str(int(x[:1]=="Q")) for x in w[ix]],object),B=B[ix],g=np.full(len(ix),"o"),E=E[ix],En=En[ix],sh=D["sheet"][ix],C=[np.asarray(c).astype(str) for c in C])
        s=score(P,1,200); row+=[s["L"],s["near"],s["bw"],s["ci"],s["body|q"]]
    allr.append(row); print(f"{n[:50]:50s} alter L {row[1]:+.2f} near {row[2]:+.2f} q {row[3]:.2f} {row[4]} | alter, words shuffled in page L {row[6]:+.2f} near {row[7]:+.2f} q {row[8]:.2f} {row[9]}",flush=True)
a=np.array([[r[1],r[6],r[2],r[7]] for r in allr]); print("books",len(a),"alter middle %.2f wrong side %.2f | shuffled: middle %.2f below .5 %.2f"%(np.median(a[:,0]),(a[:,0]>.5).mean(),np.median(a[:,1]),(a[:,1]<.5).mean()),"| near only: %.2f %.2f %.2f %.2f"%(np.median(a[:,2]),(a[:,2]>.5).mean(),np.median(a[:,3]),(a[:,3]<.5).mean()))
