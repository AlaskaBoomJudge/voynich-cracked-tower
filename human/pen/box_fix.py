"""The stored word boxes sit wrong on 10 star pages (found by the starink helper). Redo the star pages' words-only angle with starink/maps.json."""
import sys; sys.path[:0]=["human/attack_pen_ruler","human/pen"]
from lib import *; import itertools
MP=json.load(open("starink/maps.json")); F=json.load(open("human/attack_pen_ruler/main.json")); N={}
for p,q in MP.items():
    if p not in F: 
        if p!="f115r": continue
    c=z(p); A=np.array([[q[1],q[2]],[q[4],q[5]]]); u=np.linalg.solve(A,np.array([c["x"]-q[0],c["y"]-q[3]])); ins=np.zeros(len(c["x"]),bool)
    for w,bx,by,bw,bh in BX[p]: ins|=(u[0]>=bx-2)&(u[0]<=bx+bw+2)&(u[1]>=by-2)&(u[1]<=by+bh+2)
    n=int(c["lab"].max())+1; sh=np.bincount(c["lab"],weights=ins,minlength=n)/np.maximum(np.bincount(c["lab"],minlength=n),1); t=sh[c["lab"]]>.5
    l=lt(c["x"][t],c["y"][t]); f=fitw(c["th"][t]-l,c["ink"][t],np.ones(t.sum())); old=F.get(p,{}).get("text"); N[p]=f
    print(p,"old",None if not old else round(old[0],1),"fixed",round(f[0],1),"strength %.2f"%f[1],"text share old %.2f new %.2f"%((c["inb"]>.5).mean(),t.mean()))
L=[(105,114),(104,115),(106,113),(107,112),(108,111),(103,116)]; lv={f:cm([N[f"f{f}{s}"][0] for s in "rv" if f"f{f}{s}" in N]) for s_ in L for f in s_}
print("leaves",{k:round(float(v),1) for k,v in lv.items()}); d=lambda a,b:abs(gap(lv[a],lv[b])); K=sorted(lv); same=[d(*s) for s in L]; oth=[d(a,b) for a,b in itertools.combinations(K,2) if (a,b) not in L]
print("same sheet %.2f other %.2f"%(np.mean(same),np.mean(oth)))
def pairings(k):
    if not k: yield []; return
    for i in range(1,len(k)):
        for r in pairings(k[1:i]+k[i+1:]): yield [(k[0],k[i])]+r
T=np.array([sum(d(*x) for x in P) for P in pairings(K)]); s=sum(same); print("real pairing rank",int((T<s-1e-9).sum()+1),"of",len(T))
x=np.array([cm([lv[a],lv[b]]) for a,b in L]); r=np.corrcoef(x,range(6))[0,1]; print("sheets",x.round(1),"lineup r %.2f p %.3f"%(r,np.mean([abs(np.corrcoef(x[list(q)],range(6))[0,1])>=abs(r)-1e-9 for q in itertools.permutations(range(6))])))
json.dump({k:[float(v[0]),float(v[1])] for k,v in N.items()},open("human/pen/box_fix.json","w"))
