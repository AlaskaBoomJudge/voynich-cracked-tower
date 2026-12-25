"""Attack on concept 6: own code. Own parser, own measure, extra tests (spread of whole pages; per-scribe power)."""
import re,os,sys,collections
import numpy as np
H=os.path.dirname(os.path.abspath(__file__)); R=os.path.join(H,"..","..","..")
def load(f):
    out=[];cur=None;pos=0
    for l in open(os.path.join(R,f),encoding="utf8",errors="replace"):
        m=re.match(r"<(f[^.>]+)>\s+<!(.*)>",l)
        if m:
            v=dict(re.findall(r"\$(\w)=(\S)",m[2])); cur=dict(name=m[1],q=v.get("Q","0"),b=v.get("B","0"),h=v.get("H","0"),s=v.get("I","0"),pos=pos,L=[]); pos+=1; out.append(cur); continue
        m=re.match(r"<f[^>]*,.P.>\s*(.*)",l)
        if m:
            s=m[1]; top="<%>" in s; s=re.sub(r"\[([^:\]]*):[^\]]*\]",r"\1",s); s=re.sub("<->",".",s); s=re.sub(r"<[^>]*>","",s); s=re.sub(r"[{}']","",s).replace("ch","C").replace("sh","S")
            w=[x for x in re.split(r"[.,\s]+",s) if x and not set(x)&set("?@")]
            if len(w)>1: cur["L"].append((w,top))
    return [p for p in out if p["h"] in "123" and len(p["L"])>=8 and sum(len(a[0]) for a in p["L"])>=40]
def near1(a,b):
    if a==b: return 1
    if abs(len(a)-len(b))>1: return 0
    if len(a)==len(b): return int(sum(x!=y for x,y in zip(a,b))==1)
    if len(a)>len(b): a,b=b,a
    return int(any(b[:i]+b[i+1:]==a for i in range(len(b))))
C={}
def nm(a,b):
    k=(a,b) if a<b else (b,a)
    if k not in C: C[k]=near1(*k)
    return C[k]
def mat(p): w=[x for l,_ in p["L"] for x in l]; return np.array([[nm(a,b) for b in w] for a in w],float)
def setup(p):
    p["S"]=mat(p); np.fill_diagonal(p["S"],0); p["ln"]=np.repeat(np.arange(len(p["L"])),[len(l) for l,_ in p["L"]]); return p
def raw(S,ln,far=99):
    """alike pairs in a line, at most far words apart"""
    n=len(ln); i,j=np.triu_indices(n,1); ok=(ln[i]==ln[j])&(j-i<=far); i,j=i[ok],j[ok]; return np.bincount(ln[i],S[i,j],minlength=ln[-1]+1),np.bincount(ln[i],minlength=ln[-1]+1),(i,j)
if __name__=="__main__":
    rng=np.random.default_rng(3)
    for nme,f in (("ZL","data/raw/zl/ZL3b-n.txt"),("IT","replication/IT2a-n.txt")):
        P=[setup(p) for p in load(f)]; K=400; ob=[];nu=[]
        for p in P:
            o,c,(i,j)=raw(p["S"],p["ln"]); n=len(p["ln"]); S=p["S"]; N=np.empty((K,len(o)))
            for k in range(K): q=rng.permutation(n); N[k]=np.bincount(p["ln"][i],S[q[i],q[j]],minlength=len(o))
            ob.append(o);nu.append(N); p["seen"]=o.sum(); p["m"]=N.sum(1).mean(); p["sd"]=N.sum(1).std(); p["rat"]=o.sum()/max(p["m"],1e-9); p["lo"]=o; p["lm"]=N.mean(0); p["lsd"]=N.std(0)
        for h in ("123","1","2","3"):
            Q=[p for p in P if p["h"] in h]; m=np.array([p["m"] for p in Q]); s=np.array([p["seen"] for p in Q]); sd=np.array([p["sd"] for p in Q]); e=s.sum()/m.sum()
            z=(s-e*m)/(sd*np.sqrt(e)); chi=(z**2).sum()
            # lines
            r=[(p["lo"]-p["lm"])/np.sqrt(p["lm"]+.3) for p in Q]; num=den=0;NN=np.zeros(1000)
            for x in r:
                x=x-x.mean(); y=rng.permuted(np.tile(x,(1000,1)),axis=1)
                for d in range(1,7): num+=(7-d)*(x[:-d]*x[d:]).sum(); NN+=(7-d)*(y[:,:-d]*y[:,d:]).sum(1)
            lz=np.concatenate([(p["lo"]-e*p["lm"])/(p["lsd"]*np.sqrt(e)+1e-9) for p in Q if 1]); 
            print(f"{nme} scribe {h:3s} pages {len(Q)} | seen/expected {e:.3f} | own LINES p {(1+(NN>=num).sum())/1001:.3f} z {(num-NN.mean())/NN.std():.2f} | whole-page swings: chi2 {chi:.0f} on {len(Q)-1} (ratio {chi/(len(Q)-1):.2f})",flush=True)
        t=sorted(P,key=lambda p:-(p["seen"]-e*p["m"])/p["sd"])[:6]; print("   strongest pages",[(p["name"],p["h"],p["s"],int(p["seen"]),round(p["m"],1)) for p in t])
        # by section
        for k in sorted(set(p["h"]+p["s"] for p in P)):
            Q=[p for p in P if p["h"]+p["s"]==k]; print("  ",k,len(Q),"pages seen/expected %.2f"%(sum(p["seen"] for p in Q)/sum(p["m"] for p in Q)),end=";")
        print()
