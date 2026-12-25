import re,os,random
from collections import defaultdict
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),"..","..","..")
F={"ZL":"data/raw/zl/ZL3b-n.txt","IT":"replication/IT2a-n.txt"}
def voy(which,hands):
    pages=[];cur=None
    for l in open(os.path.join(R,F[which]),encoding="utf8",errors="replace"):
        l=l.strip()
        m=re.match(r"<(f\w+)>",l)
        if m:
            h=re.search(r"\$H=(\w)",l);q=re.search(r"\$Q=(\w)",l);b=re.search(r"\$B=(\w)",l)
            cur=None
            if h and h[1] in hands: cur=dict(name=m[1],sheet=(q[1] if q else "?")+(b[1] if b else "?"),L=[],top=[],cut=[],end=[]);pages.append(cur)
            continue
        m=re.match(r"<f\w+\.\d+\w*,.P.>(.*)",l)
        if not m or cur is None: continue
        s=m[1];top="<%>" in s;end="<$>" in s
        s=re.sub(r"<!.*?>","",s).replace("<->","|");s=re.sub(r"<.*?>","",s);s=re.sub(r"\[(.*?):.*?\]",r"\1",s);s=re.sub(r"@\d+;?","?",s);s=re.sub(r"[{}']","",s)
        for a,b in(("cth","T"),("ckh","K"),("cph","P"),("cfh","F"),("ch","C"),("sh","S")): s=s.replace(a,b)
        segs=[[w for w in re.split(r"[.,\s]+",g) if w] for g in s.split("|")]
        w=sum(segs,[])
        if len(w)>1: cur["L"].append(w);cur["top"].append(top);cur["cut"].append(len(segs[0]));cur["end"].append(end)
    return [p for p in pages if len(p["L"])>4]
def text(path,n=25,maxl=2000,sq=True):
    L=[l.split() for l in open(os.path.join(R,path),encoding="utf8",errors="replace")]
    L=[[re.sub(r"[\W\d_]","",w) for w in l] for l in L];L=[[w for w in l if w] for l in L];L=[l for l in L if len(l)>1][:maxl]
    return [dict(name=str(i),sheet=str(i//(4*n)),L=L[i:i+n],top=[k%8==0 for k in range(len(L[i:i+n]))],cut=[len(l) for l in L[i:i+n]],end=[0]*n) for i in range(0,len(L)-4,n)]
def ed(a,b):
    p=list(range(len(b)+1))
    for i,x in enumerate(a,1):
        q=[i]
        for j,y in enumerate(b,1): q.append(min(p[j]+1,q[-1]+1,p[j-1]+(x!=y)))
        p=q
    return p[-1]
def frozen(p,k):
    """places of words within k edits of a neighbour (k scaled: more than half the letters shared)"""
    z=set()
    for i,l in enumerate(p["L"]):
        for j in range(len(l)-1):
            if min(len(l[j]),len(l[j+1]))>=3 and ed(l[j],l[j+1])<=k: z|={(i,j),(i,j+1)}
    return z
def swap(P,r,near=0,fz=None):
    out=[]
    for n,p in enumerate(P):
        L=[list(l) for l in p["L"]];g=defaultdict(list);ph=r.randrange(near) if near else 0
        for i,l in enumerate(L):
            for j,w in enumerate(l):
                if fz is not None and (i,j) in fz[n]: continue
                g[w[0],w[-1],j==0,j==len(l)-1,p["top"][i],(i+ph)//near if near else 0].append((i,j))
        for v in g.values():
            w=[L[i][j] for i,j in v];r.shuffle(w)
            for (i,j),x in zip(v,w): L[i][j]=x
        out.append({**p,"L":L})
    return out
if __name__=="__main__":
    import sys;sys.path.insert(0,os.path.join(R,"crazy/cloth-tune"));import load
    for f in F:
        for h in("1","2","3"):
            P=voy(f,h);Q=load.voy(f,h);print(f,h,len(P),len({p["sheet"] for p in P}),sum(len(p["L"]) for p in P),sum(len(w) for p in P for l in p["L"] for w in l),"same as theirs:",[p["L"] for p in P]==[q["lines"] for q in Q])
            r=random.Random(1);S=swap(P,r);N=swap(P,r,5)
            for nm,X in(("real",P),("swap",S),("near",N)):
                a=[ed(x,y) for p in X for l in p["L"] for x,y in zip(l,l[1:]) if min(len(x),len(y))>=3]
                print("   ",nm,"neighbour pairs 0,1,2 edits",[round(sum(e==k for e in a)/len(a),4) for k in(0,1,2)])
