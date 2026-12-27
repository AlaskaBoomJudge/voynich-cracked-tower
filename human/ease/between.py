"""Owner's idea: one person, long breaks, changing spelling. Drift = in-between pages; a break or another person = a gap. Exploratory.
Each page is placed on the line between hand label 1 and hand label 2 PLANT pages (same subject), by sign pairs inside words, learned without its own sheet. 0 = typical label 1, 1 = typical label 2.
Control: what a mixed page would look like (words drawn half and half), and spread expected from page length alone."""
from rules import *
pl={}
for r in open("data/raw/zl/ZL3b-n.txt",encoding="utf8",errors="replace"):
    m=re.match(r"^<(f\d+[rv]\d?)>\s*<!(.*?)>",r)
    if m: pl[m[1]]=dict(re.findall(r"\$([A-Z])=(\w)",m[2]))
W={p:[w for f,l in L if not f for w in l[1:-1] if w] for p,L in PG.items()}; W={p:w for p,w in W.items() if len(w)>=30}
def vec(ws):
    c=Counter(z for w in ws for z in zip(("#",)+w,w+("#",))); n=sum(c.values()); return {k:math.sqrt(v/n) for k,v in c.items()}
V={p:vec(w) for p,w in W.items()}; K=sorted({k for v in V.values() for k in v}); M=lambda v:np.array([v.get(k,0) for k in K]); X={p:M(v) for p,v in V.items()}
plant=lambda p:pl.get(p,{}).get("I")=="H"; H1=[p for p in X if INFO[p]=="1" and plant(p)]; H2=[p for p in X if INFO[p]=="2" and plant(p)]
def axis(ex):
    a=np.mean([X[p] for p in H1 if fold(p)!=ex],0); b=np.mean([X[p] for p in H2 if fold(p)!=ex],0); return a,b
def at(x,ex): a,b=axis(ex); d=b-a; return float((x-a)@d/(d@d))
P={p:at(X[p],fold(p)) for p in X}
def bar(ps): h,_=np.histogram([P[p] for p in ps],np.arange(-.6,1.85,.15)); return " ".join("%2d"%x if x else " ." for x in h)
print("label 1 plant pages",len(H1),"label 2 plant pages",len(H2)); print(" "*34+" ".join("%2d"%round(10*x) for x in np.arange(-.525,1.8,.15)),"(tenths)")
for n,q in (("label 1, plants",H1),("label 2, plants",H2)): print(f"{n:34s}{bar(q)}  mean {np.mean([P[p] for p in q]):.2f} spread {np.std([P[p] for p in q]):.2f}")
for h in "12345":
    for I in sorted({pl.get(p,{}).get("I","?") for p in X if INFO[p]==h}):
        q=[p for p in X if INFO[p]==h and pl.get(p,{}).get("I","?")==I]
        if I!="H" and q or h in "35" and q: print(f"{'label '+h+', kind '+I:34s}{bar(q)}  mean {np.mean([P[p] for p in q]):.2f}")
r=random.Random(1); a=[w for p in H1 for w in W[p]]; b=[w for p in H2 for w in W[p]]; n=int(np.median([len(W[p]) for p in H1+H2]))
for s in (0,.25,.5,.75,1): z=[at(M(vec([r.choice(b if r.random()<s else a) for _ in range(n)])),-1) for _ in range(300)]; print(f"made page, {int(100*s):3d}% label 2 words: mean {np.mean(z):.2f} spread {np.std(z):.2f}")
q=H1+H2; mid=[p for p in q if .35<P[p]<.65]; print("in-between plant pages (.35 to .65):",[(p,INFO[p],round(P[p],2)) for p in mid]); print("in-between, all others:",[(p,INFO[p],pl.get(p,{}).get('I'),round(P[p],2)) for p in X if .35<P[p]<.65 and p not in q])
