"""Exploratory: does ink darkness at the foot of a front carry on at the top of its own back? Arrow = (front foot -> back top) minus (back foot -> front top). Every page centered inside label x picture kind x side."""
import sys; sys.path[:0]=["human/attack_pen_ruler","human/pen"]
from lib import *
g=np.random.default_rng(4); D={}
for f in sorted(os.listdir("human/attack_pen_ruler/cache")):
    p=f[:-4]
    if not re.match(r"f\d+[rv]$",p) or p not in I: continue
    c=z(p); t=c["inb"]>.5
    if t.sum()<1500: continue
    y=c["y"][t]; k=c["dk"][t]; w=c["ink"][t]; q=np.quantile(y,[0,.12,.88,1]); r=np.quantile(y,[.25,.75])
    D[p]={"dark":[np.log(np.median(k[y<=r[0]])),np.log(np.median(k[y>=r[1]]))],"width":[np.log(np.mean(w[y<=r[0]])),np.log(np.mean(w[y>=r[1]]))]}
H=lambda p:"3" if p=="f115r" else I[p].get("H"); grp=lambda p:(H(p),I[p].get("I"))
LV=[(f"f{n}r",f"f{n}v") for n in range(1,117) if f"f{n}r" in D and f"f{n}v" in D and grp(f"f{n}r")==grp(f"f{n}v")]
def run(tag,L,m):
    G=defaultdict(list); [G[grp(a)].append((a,b)) for a,b in L]; G={k:v for k,v in G.items() if len(v)>3}; A=[]
    for v in G.values():
        x=np.array([D[a][m]+D[b][m] for a,b in v]); x-=x.mean(0); x/=x.std(0); A.append(x)
    x=np.vstack(A) if A else np.zeros((0,4))
    if len(x)<8: print(tag,m,"too few"); return
    fw=(x[:,1]*x[:,2]); bw=(x[:,3]*x[:,0]); d=fw-bw; s=np.sign(g.random((20000,len(d)))-.5); p=np.mean(abs((s*d).mean(1))>=abs(d.mean()))
    print(f"{tag:26s} {m:6s} n {len(x)} | front foot-back top {fw.mean():+.2f} | back foot-front top {bw.mean():+.2f} | arrow {d.mean():+.2f} p {p:.3f} | page top-own foot {np.mean([x[:,0]*x[:,1],x[:,2]*x[:,3]]):+.2f}")
for m in ("dark","width"):
    run("all",LV,m)
    for t,k in (("A plants",("1","H")),("bathing",("2","B")),("stars",("3","S"))): run(t,[l for l in LV if grp(l[0])==k],m)
    # next leaf in today's order, back foot -> next front top
    N=[(f"f{n}v",f"f{n+1}r") for n in range(1,116) if f"f{n}v" in D and f"f{n+1}r" in D and grp(f"f{n}v")==grp(f"f{n+1}r")]; run("back to next leaf today",N,m)
print("\nstar section, robustness")
ST=[l for l in LV if grp(l[0])==("3","S")]; print("leaves",[a[:-1] for a,b in ST])
for m in ("dark","width"):
    run("last section only",[l for l in ST if l[0]!="f58r"],m); run("without 104 and 115",[l for l in ST if l[0] not in ("f104r","f115r")],m); run("without 103 and 116",[l for l in ST if l[0] not in ("f103r","f116r")],m); run("without 103 105 108",[l for l in ST if l[0] not in ("f103r","f105r","f108r")],m)
    for l in ST: run("  minus "+l[0][:-1],[k for k in ST if k!=l],m)
# foot to foot: same patch of skin on both sides
x=np.array([D[a]["dark"]+D[b]["dark"] for a,b in ST]); x=(x-x.mean(0))/x.std(0); print("same patch of skin: foot-foot %+.2f top-top %+.2f; carry on %+.2f; wrong way %+.2f"%tuple((x[:,i]*x[:,j]).mean() for i,j in ((1,3),(0,2),(1,2),(3,0))))
for s,t in (((105,114),""),((104,115),""),((106,113),""),((107,112),""),((108,111),""),((103,116),"")): pass
E=lambda P,Q:[(f"f{a}v",f"f{b}r") for a,b in P if f"f{a}v" in D and f"f{b}r" in D]
S6=[(105,114),(104,115),(106,113),(107,112),(108,111),(103,116)]
for t,L in (("inner face a-back to b-front",E(S6,0)),("outer face b-back to a-front",E([(b,a) for a,b in S6],0))):
    if len(L)<5: print(t,len(L),"too few"); continue
    y=np.array([[D[a]["dark"][1],D[b]["dark"][0],D[b]["dark"][1],D[a]["dark"][0]] for a,b in L]); y=(y-y.mean(0))/y.std(0); print(t,"n",len(L),"foot to top %+.2f reverse %+.2f"%((y[:,0]*y[:,1]).mean(),(y[:,2]*y[:,3]).mean()))
