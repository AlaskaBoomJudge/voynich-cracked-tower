"""Battle's own way of redrawing (tests inside each kind, texts, judged sheets), but without the paragraph tops. Is the skribe's lead still settled?"""
from weights2 import *
SUB,ZE=pickle.load(open(H.parent/"judge1_redraw.pkl","rb"))
def mk(k,v,r,z0): 
    if v is None or not math.isfinite(v) or z0 is None: return 0.
    q=(v-z0)/RU[r][k][1]; q=0 if k[1] in ONE and q*ONE[k[1]]<0 else q; return min(1,max(0,(4-abs(q))/3))
Sh={}
for r in RS:
    ks=[k for a,k in ZE if a==r]
    for i in ("skribe","drift","echo"):
        q=[{t:np.mean([mk(("Round one",t),m.get(("Round one",t)),r,(ZE[r,k][1] if t in ONE else ZE[r,k][0]).get(("Round one",t))) for m in SUB[i,r,k]]) for x in TE.values() for t in x} for k in ks]; mu={t:np.mean([x[t] for x in q]) for t in q[0]}; Sh[i,r]=[{t:x[t]-mu[t] for t in x} for x in q]
for nm,ks in (("all kinds",range(1,8)),("without paragraph tops",(1,2,3,4,5,7))):
    w=[0,0]; n=1000
    for _ in range(n):
        p={k:g.choice(TE[k],len(TE[k])) for k in ks}; t={r:g.integers(40,size=40) for r in RS}; s={r:g.integers(len(Sh["drift",r])) for r in RS}
        f=lambda i:np.mean([np.mean([np.mean([D[i,r]["Round one",x][t[r]].mean()+Sh[i,r][s[r]][x] for x in p[k]]) for k in ks]) for r in RS]); a,b,c=map(f,("skribe","drift","echo")); w[0]+=a>b; w[1]+=a>max(b,c)
    print(nm,f": skribe ahead of drift in {100*w[0]/n:.0f}%, of both drift and echo in {100*w[1]/n:.0f}% of redraws")
