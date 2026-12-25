"""Where does the text's power to predict its own other half come from? No guide, no solving. Gain per 1000 pairs, split by kind of pair and by distance."""
from voyrun import *
from loose import split
def ed1(a,b):
    if a==b: return False
    if abs(len(a)-len(b))>1: return False
    if len(a)==len(b): return sum(x!=y for x,y in zip(a,b))==1
    if len(a)>len(b): a,b=b,a
    return any(b[:i]+b[i+1:]==a for i in range(len(b)))
def decomp(s,b=500,K=130):
    tot=collections.Counter(); n=0; dist=[0,0,0]
    for T1,t,Y,u in pairup(s,b,K):
        nm=t.names; m=len(nm); same=np.eye(m,dtype=bool); near=np.array([[ed1(x,y) for y in nm] for x in nm]); a=2.
        for d in range(3):
            E=np.outer(Y.f,Y.f)*Y.N[d]; Eg=np.outer(t.f,t.f)*t.N[d]; r=(t.C[d]+a)/(Eg+a); g=Y.C[d]*np.log(r)-E*(r-1); dist[d]+=g.sum(); tot["same word"]+=g[same].sum(); tot["one sign apart"]+=g[near].sum(); tot["other words"]+=g[~same&~near].sum()
        n+=sum(x.sum() for x in Y.C)
    f=lambda v:round(1000*v/n); return f(sum(tot.values())),{k:f(v) for k,v in tot.items()},[f(x) for x in dist]
def bylines(ed,hs,seam=0):
    from fill import voy,seambook
    f={"ZL":"data/raw/zl/ZL3b-n.txt","IT":"replication/IT2a-n.txt"}[ed]; out=[]
    for h in hs:
        t=voy(f,h)
        if seam: t=seambook(t,np.random.default_rng(seam*10+int(h)))
        cur=None
        for i in range(len(t.words)):
            if (h,int(t.piece[i]))!=cur: cur=(h,int(t.piece[i])); out.append((cur,[]))
            out[-1][1].append(str(t.words[i]))
    return out
def linehalves(s,n=60): # put lines into blocks so that halves() works on sections of whole lines
    return s
if __name__=="__main__":
    C=cut(P("columella*.tess"),20000)
    J=[("Columella",C)]+[(f"Columella, {k} spellings",split(C,300,k)) for k in(2,3,5)]+[("German gospels",gospel("German",20000)),("Korean gospels",gospel("Korean",20000))]
    for hs in("23","2","3","1"):
        J+=[(f"Voynich ZL {hs}",vtext("ZL",hs)),(f"Voynich IT {hs}",vtext("IT",hs))]+[(f"  seam book {i} of {hs}",vtext("ZL",hs,i)) for i in range(1,5)]+[(f"  shuffled in pages {i} of {hs}",shuf(vtext("ZL",hs),i)) for i in(1,2)]
    for i in(1,2): J.append((f"self-copying {i}",made(f"data__controls__selfcitation__selfcite_seed{i}.txt",20000)))
    print("gain per 1000 pairs | by kind | at distance 1, 2, 3")
    for k,s in J: a,b,c=decomp(s); print(f"{k:32s} {a:+5d} | {b} | {c}",flush=True)
