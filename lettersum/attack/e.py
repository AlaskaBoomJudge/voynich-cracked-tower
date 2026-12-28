"""e.py: why do the two plantings differ? sums past the line end in the FINISHED planted text: real, and chance under swaps inside the page (what the fit check can use)."""
import sys; sys.path.insert(0,"lettersum/attack"); from a import *
s,Z=X.glob("ZL"); R=s.rows(0,"fit"); n=s.n[R["i"]]; g=np.random.default_rng(0)
def ch(k,S): r=k[R["r"]]; return (S[r][R["own"]]>n).mean(),np.mean([(S[r[X.permg(R["g"],g)]][R["own"]]>n).mean() for _ in range(20)])
for kind in range(3):
    for m in("tiny","small","loose","even"):
        for f in(0,.2,.3):
            o=[]
            for r in range(12):
                q=plant(s,kind,m,f,np.random.default_rng([11,kind,len(m),ord(m[0]),int(f*10),r])); 
                if q: o.append((q[3],)+ch(q[0],q[2]))
            print("mine",kind,m,f,"chance before planting %.3f | after: real %.3f chance %.3f, gap in lines %.0f"%(*np.mean(o,0),len(n)*np.mean([c-b for a,b,c in o])))
    for w in(0,1):
        for f in(0,.2,.3):
            o=[]
            for r in range(12):
                q=X.plant(s,Z,0,kind,w,0.,np.random.default_rng([5,kind,w,r]),f)
                if q: S=X.sums(s.F[0],np.arange(len(s.F[0]["K"])),kind,q[2]); o.append((q[4],)+ch(q[1],S))
            print("original",kind,("small","wide")[w],f,"chance before planting %.3f | after: real %.3f chance %.3f, gap in lines %.0f"%(*np.mean(o,0),len(n)*np.mean([c-b for a,b,c in o])))
