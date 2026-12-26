"""Pages where the finder and the word rectangles disagree: try shifted maps (sideways and by a line or two), keep the one the signs fit best, then refit the sideways map from the found signs."""
import lib
from align import *
lib_U=U
ZL=loci("data/raw/zl/ZL3b-n.txt"); BL=voy.boxlines()
def wide(r,m,pad):
    q=dict(r); w="".join(x[0] for x in r["W"]); s=max(0,int(r["bx"][0]-pad)); e=int(r["bx2"][-1]+pad); G=r["G"][:,s:e]; X=feat(G)
    if len(X)<sum(NS.get(c,DEF) for c in w)+2: return None
    ids,kind,sc=m.vit(X,w,edge=6.); n=len(w); f=[];st=[]; L=m.ll(X); f=L[np.arange(len(X)),ids][kind>=0].mean(); st=[s+np.where(kind==i)[0][0]*DC for i in range(n)]; en=[s+(np.where(kind==i)[0][-1]+1)*DC for i in range(n)]
    return f,st,en
def ev(p,mp,mod,cand=None,n=6):
    Z={p:ZL[p]}; o,adv=strips(p,mp,Z,BL,top=n); o=[r for r in o if len(r["bx"])==len(r["W"]) and not any(x[3]=="|" for x in r["W"][:-1])] or o
    if cand is None: o=sorted(o,key=lambda r:-len(r["W"]))[:n]
    res=[];X=[]
    for r in o:
        a=wide(r,mod,3.2*U)
        if not a: continue
        res.append(a[0]); k=np.cumsum([0]+[len(x[0]) for x in r["W"]])
        if len(r["bx"])==len(r["W"]) and a[0]>14: X+=[(r["bx"][i],a[1][k[i]],r["z"]) for i in range(len(r["W"]))]
    return (np.mean(res) if res else -99),X
def go(a):
    p,bases,mod=a; B=BL[p]; ys=[np.mean([r[2]+r[4]/2 for r in l]) for l in B]; pit=np.median(np.diff(sorted(ys))) if len(ys)>1 else 20; T=[]
    k=Image.open(photo(p)[0]).size[0]/1400
    for b in bases:
        for dy in(0,-pit,pit,-2*pit,2*pit):
            for dx in(0,-55,55,-110,110,165):
                m=dict(b); m["x0"]+=dx; m["y0"]+=dy*m["sy"]
                try: f,X=ev(p,m,mod,n=4)
                except Exception: continue
                T.append((f,m,X,(dx,round(dy))))
    T.sort(key=lambda t:-t[0]); f,m,X,s=T[0]
    for it in range(2):    # refit sideways
        f2,X=ev(p,m,mod,n=14); X=np.array(X)
        if len(X)<8: break
        d=(X[:,1]-X[:,0])*X[:,2]/k; bx0=np.median(d); m=dict(m); m["x0"]+=float(bx0)
    return p,m,round(f,1),s,round(ev(p,m,mod)[0],1),round(float(bx0),1) if len(X)>=8 else None
if __name__=="__main__":
    mod=pickle.load(open("squeeze/model.pkl","rb")); old=pages(); new=json.load(open("squeeze/registration.json")); ch=json.load(open("squeeze/registration_choice.json")); ink={}
    for l in open("edges/fit/ink.txt"):
        q=re.match(r"(f\w+) fit \[ *(\S+) +(\S+) +(\S+) +(\S+?) *\]",l)
        if q: ink[q[1]]=dict(sx=float(q[2]),x0=float(q[3]),sy=float(q[4]),y0=float(q[5]))
    J=[]
    for p,c in ch.items():
        bad=min(c[2] if c[0]=="old" else 1,c[4] if c[0]=="new" else 1)
        if bad>.24 and p in ZL and p in BL: J.append((p,[old[p],new[p]]+([ink[p]] if p in ink else []),mod))
    F=json.load(open("squeeze/repaired.json")) if os.path.exists("squeeze/repaired.json") else {}; J=[j for j in J if j[0] not in F]; print(len(J),"pages")
    with Pool(3) as q:
        for x in q.imap_unordered(go,J,chunksize=1): print(x[0],*x[2:],flush=True); F[x[0]]=x[1]; json.dump(F,open("squeeze/repaired.json","w"))
