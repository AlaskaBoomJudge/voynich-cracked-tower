"""(a) plant 'whole front p, op, qop added' in Voynich stand-in first lines; (b) the count in fakes; (c) known share in fakes"""
import sys; sys.path.insert(0,"reduced/attack")
import rivals; from rivals import *
rivals.NH=2
print("(a) front planted: true story 'whole front added', p+ch")
for s in range(5):
    rg=np.random.default_rng(300+s); P=pseudo(pages("ZL"),rg); N=sum(len(g["T"]) for g in P); S=[(a,b) for a,g in enumerate(P) for b,w in enumerate(g["T"]) if w[0] in "CS"]; rg.shuffle(S)
    for a,b in S[:int(.105*N)]: P[a]["T"][b]=["9","o9","qo9"][rg.choice(3,p=[.25,.46,.29])]+P[a]["T"][b]
    W=World(P,seed=s,ns=6000); t=table(W,"",quiet=True,splits=10)["B"]; print(f"   n {t['n']:.0f} wins {nm(t['order'][0],'B')} | shortfall of the truth {t['s']['<~']:+.0f}, of ke {t['s']['ke']:+.0f}, of k {t['s']['k']:+.0f} | look of the truth {t['l']['<~']:.1f}, ke {t['l']['ke']:.1f}",flush=True)
print("(b, c) fakes"); G={"k words":lambda w:"k" in w and not set(w)&set("KT"),"  k+e":lambda w:"ke" in w,"t words":lambda w:"t" in w and not set(w)&set("kKT"),"no tall sign":lambda w:not set(w)&set("ktTK")}
for f in("skribe_as_published","skribe_refitted","syllable_as_published","e3_published","BOOK"):
    P=pages("ZL") if f=="BOOK" else skribe(f,(0,1)); 
    W=World(P,ns=500); n=W.nT.sum(); np9=sum(map(len,W.p))+sum(W.n8); L=[w for g in P for w in g["L"]]; print(f"  {f}: first-line inner words {n}, with p/f {100*np9/n:.0f}% (other lines {100*np.mean([bool(set(w)&set('98')) for w in L]):.1f}%); p+ch/sh {sum(W.parse(u,'B') is not None for l in W.p for u in l)}")
    if np9<100: continue
    print("     missing as % of the new words:"," | ".join(f"{k.strip()} {100*(x[:,0].sum()-x[:,1].sum())/np9:.0f}%" for k,x in W.classes(G).items()))
    kn=defaultdict(set); [kn[w].add(g["s"]) for g in P for w in g["L"]]
    for z in("ke","k","kC","<C","te"):
        v=[]
        for gi,l in enumerate(W.p):
            for u in l:
                q=W.parse(u,"B")
                if q and q[1][1]=="C": i,c,r=q; w=("" if z[0]=="<" and c[0] in("^","^o","qo") else u[:i])+z.strip("<")+r; v.append(len(kn.get(w,set())-{P[gi]["s"]})>0)
        print(f"     pch as {'front dropped' if z[0]=='<' else sh(z)} known {100*np.mean(v):.0f}%",end="")
    print()
