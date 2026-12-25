"""ADDED AFTER SCORES WERE SEEN: how firm are the three boards? -> later.txt"""
from report2 import *
def al(lab,tk):
    f=lambda i:np.mean([100*np.mean([np.mean([mean[i,r][IX[r][t]] for t in v]) for v in tk.values() if v]) for r in RS]); print(f"{lab:46s}"+"  ".join(f"{i} {f(i):.0f}" for i in sorted(RANKED,key=lambda i:-f(i))))
al("34 tests as ranked",TK); [al("without "+KN[k],{a:v for a,v in TK.items() if a!=k}) for k in K7]; al("without the five table tests",{a:[t for t in v if t[1] not in ONE] for a,v in TK.items()})
print("\naverage rank with one program per author, ours is ..."); 
for o in ("drift","big","echo","stream"): ids=[o,"skribe","e3","syll","markelov","chain","shuffled"]; R=ranks(OL,ids); print("  ",o,{i:round(R[i],1) for i in sorted(ids,key=lambda i:R[i])})
print("head to head on the three lists that are not the skribe's:",{i:[round(float(OL[i][j]),1) for j in (0,2,3)] for i in ("skribe","drift","big")})
G=np.random.default_rng(3); a={(i,r):(np.array([[x[1] for x in o] for o in D2[i,r]["boost"]]),np.array([x[2] for x in D2[i,r]["boost"][0]],float)) for i in ("skribe","drift") for r in RS}; c=[]
for _ in range(2000):
    d=[]
    for r in RS: w=a["drift",r][1]; s=G.integers(len(w),size=len(w)); f=lambda i:np.average(a[i,r][0][G.integers(8,size=8)].mean(0)[s],weights=w[s]); d.append(f("drift")-f("skribe"))
    c.append(np.mean(d))
print("second detective: skribe harder to spot than the drift wheel in %.0f%% of redraws"%(100*np.mean(np.array(c)>0)))
