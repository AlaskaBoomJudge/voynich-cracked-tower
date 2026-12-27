"""Are the label 1 jar-and-root pages halfway between the two plant styles, or off to one side? Pages pooled; words cut to equal totals; leftover = distance not explained by the best mix."""
from between import *
pool=lambda q:[w for p in q for w in W[p]]; PH=[p for p in X if INFO[p]=="1" and pl.get(p,{}).get("I")=="P"]; r=random.Random(2); n=1100
def mix(t,A,B):
    a,b=M(vec(A)),M(vec(B)); d=b-a; s=float((t-a)@d/(d@d)); return s,float(np.linalg.norm(t-a-s*d))
def halves_of(q): q=q[:]; r.shuffle(q); return q[::2],q[1::2]
O=defaultdict(list)
for _ in range(200):
    a1,a2=halves_of(H1); b1,b2=halves_of(H2); f=lambda q:[r.choice(pool(q)) for _ in range(n)]; A,B=pool(a1),pool(b1); ph=[r.choice(PH) for _ in PH]
    O["jar pages"].append(mix(M(vec(f(ph))),A,B)); O["other plant pages, label 1"].append(mix(M(vec(f(a2))),A,B)); O["other plant pages, label 2"].append(mix(M(vec(f(b2))),A,B)); O["true 60/40 mix of those"].append(mix(M(vec([r.choice(pool(a2) if r.random()<.6 else pool(b2)) for _ in range(n)])),A,B))
print("\n=== halfway?",len(PH),"jar pages")
for k,v in O.items(): v=np.array(v); print(f"{k:32s} place {v[:,0].mean():.2f} [{np.percentile(v[:,0],2.5):.2f},{np.percentile(v[:,0],97.5):.2f}]  leftover {v[:,1].mean():.3f} [{np.percentile(v[:,1],2.5):.3f},{np.percentile(v[:,1],97.5):.3f}]")
def sh(q,f): c=[w for p in q for w in W[p]]; return 100*np.mean([f(w) for w in c])
TS={"ends edy":lambda w:w[-3:]==("e","d","y"),"starts qo":lambda w:w[:2]==("q","o"),"starts ch or sh":lambda w:w[0] in("ch","sh"),"ends ol/or":lambda w:w[-2:] in(("o","l"),("o","r")),"ends al/ar":lambda w:w[-2:] in(("a","l"),("a","r")),"ends eey":lambda w:w[-3:]==("e","e","y"),"has cth":lambda w:"cth" in w,"is daiin":lambda w:w==u("daiin")}
print(f"{'% of words':18s}plants 1   jars 1  plants 2"); [print(f"{k:18s}{sh(H1,f):8.1f} {sh(PH,f):8.1f} {sh(H2,f):8.1f}") for k,f in TS.items()]
