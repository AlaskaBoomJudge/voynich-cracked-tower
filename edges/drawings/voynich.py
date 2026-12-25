"""The one run on the real drawings, after practice passed."""
from base2 import *
def line(n,P,fns=FN,B=1000,match=True):
    if sum(p[3]=="g" for p in P)<15: print(n,"too few");return
    z=Score(P,fns,match); a=z.calc("off");b=z.calc("raw");x=z.boot("off",B);y=z.boot("raw",B); q=lambda v:"%.2f to %.2f"%tuple(np.nanpercentile(v,[2.5,97.5])); us=len(np.unique(z.S[z.g]))
    print(f"{n:34s} | {len(z.g)} on {us} sheets | MAIN {max(a[3],b[3]):.2f} ({q(np.maximum(x[:,3],y[:,3]))}) | off {a[3]:.2f} ({q(x[:,3])}) bits {a[0]:.3f} of {a[1]:.3f} | raw {b[3]:.2f} ({q(y[:,3])}) bits {b[0]:.3f} of {b[1]:.3f} | line ends off {a[4]:.2f} ({q(x[:,4])}) raw {b[4]:.2f} ({q(y[:,4])})",flush=True); return z
if __name__=="__main__":
    boxes={}
    for r in csv.DictReader(open(os.path.join(ROOT,"interruptions/measured.csv"),encoding="utf8")): boxes[(r["page"],r["locus"],int(r["pos"]),units(r["a"]),units(r["b"]))]=float(r["distance"])
    def deep(w):
        while True:
            c=split(w)[1]
            if c==w or len(c)<1: return w
            w=c
    for src in FILES:
        R=read(src);P=pairs(R)
        for sc in("1","2","3","23","123"): line(f"{src} scribe {sc}",[p for p in P if p[2] in sc])
        for sc in("1","23"):
            Q=[p for p in P if p[2] in sc]; print("  checks, scribe",sc)
            line("  place matched only (first rule)",Q,match=False,B=300); line("  without paragraph top lines",[p for p in Q if not p[7]],B=300); line("  certain spaces only",[p for p in Q if p[4]!=","],B=300)
            line("  all front signs taken off",Q,{"off":(VO[0],lambda w:deep(w)[0]),"raw":RAW},B=300); line("  words of 3+ signs",[p for p in Q if len(p[8])>2 and len(p[9])>2],B=300)
            # any tie at all at drawings, not only the ordinary one: shuffle right words within page
            r=np.random.default_rng(0);g=[p for p in Q if p[3]=="g"]; pg=code([p[0] for p in g])
            for nm,fn in(("off",VO),("raw",RAW)):
                a=code([fn[0](p[8]) for p in g]);b=code([fn[1](p[9]) for p in g])
                def mi(b): N=np.bincount(a*50+b,minlength=50*(a.max()+1)).reshape(-1,50)/len(a);e=N.sum(1,keepdims=True)*N.sum(0);k=N>0;return (N[k]*np.log2(N[k]/e[k])).sum()
                t=mi(b);N=[]
                for _ in range(500): c=b.copy();o=np.argsort(pg+r.random(len(pg))*.9,kind="stable");o2=np.argsort(pg,kind="stable");c[o2]=b[o];N.append(mi(c))
                print(f"   any tie at drawings, {nm}: {t:.3f} bits, shuffled within page {np.mean(N):.3f} +- {np.std(N):.3f}, share of shuffles as high {np.mean(np.array(N)>=t):.3f}")
            if src=="ZL":
                d=np.array([boxes.get((p[0],R[p[10]]["loc"],p[11]+1,p[8],p[9]),np.nan) for p in Q]);K=np.array([p[3] for p in Q]);z=Score(Q,FN,match=False)
                print("   by width (median word widths), mean tie bits off / raw, n")
                for k,cu in(("o",(-9,.1,.2,.3,9)),("g",(-9,.5,1,2,99))):
                    for lo,hi in zip(cu,cu[1:]):
                        i=np.flatnonzero((K==k)&(d>=lo)&(d<hi)&~np.isnan(z.E["raw"]))
                        if len(i): print(f"     {'space' if k=='o' else 'drawing':8s}{lo:5} to {hi:4}: {z.E['off'][i].mean():.3f} +- {z.E['off'][i].std()/len(i)**.5:.3f} / {z.E['raw'][i].mean():.3f} +- {z.E['raw'][i].std()/len(i)**.5:.3f}, {len(i)}")
