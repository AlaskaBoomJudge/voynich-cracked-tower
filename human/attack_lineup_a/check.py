"""Own recomputation; does not import lineup.py. lib.py is used only to measure f115r from its cached strokes."""
import json,math,itertools,sys,re
import numpy as np
from collections import defaultdict
F=json.load(open("human/attack_pen_ruler/main.json")); R=json.load(open("human/attack_sheet_ruler/pages.json"))
L=[(105,114),(104,115),(106,113),(107,112),(108,111),(103,116)]
def circ(v):
    s=sum(math.sin(math.radians(2*a)) for a in v); c=sum(math.cos(math.radians(2*a)) for a in v); return math.degrees(math.atan2(s,c))/2%180
lin=lambda v:sum(v)/len(v)
A1={p:x["text"][0] for p,x in F.items() if x.get("text") and x["text"][1]>=1.25}; A2={p:x["edge"] for p,x in R.items() if x["edge_s"]>=.26}
def build(A,m=circ,how="leaf",drop=()):
    o=[]
    for s in L:
        lv=[[A[f"f{f}{x}"] for x in "rv" if f"f{f}{x}" in A and f"f{f}{x}" not in drop] for f in s]; lv=[v for v in lv if v]
        o.append(m([m(v) for v in lv]) if how=="leaf" else m(sum(lv,[])))
    return np.array(o)
def perm(x,pos=None):
    n=len(x); pos=np.arange(n) if pos is None else np.array(pos); r=np.corrcoef(pos,x)[0,1]
    c=[abs(np.corrcoef(pos,np.array(q))[0,1])>=abs(r)-1e-9 for q in itertools.permutations(x)]; return r,sum(c)/len(c),len(c)
P=lambda t,x,pos=None:print(f"{t:44s}",np.round(x,2),"r %+.3f p %.3f (%d orders)"%perm(x,pos))
print("== recompute"); P("ruler 1",build(A1)); P("ruler 2",build(A2))
print("star pages used, ruler 1:",sum(f"f{f}{s}" in A1 for l in L for f in l for s in "rv"),"ruler 2:",sum(f"f{f}{s}" in A2 for l in L for f in l for s in "rv"))
for s in ("f115r","f115v","f116r","f116v"): print("  ",s,"ruler1",F.get(s,{}).get("text"),"in file",s in F,"nt",F.get(s,{}).get("nt"),"| ruler2",{k:R[s][k] for k in("edge","edge_s","words")} if s in R else None)
print("== averaging"); P("plain average",build(A1,lin)); P("all pages equal",build(A1,how="page")); P("ruler 2 plain",build(A2,lin)); P("ruler 2 without f115r (same pages)",build(A2,drop=("f115r",)))
for z in ("text_oldtilt","raw","full"): P("ruler 1 variant "+z,build({p:x[z][0] for p,x in F.items() if x.get(z)}))
sys.path[:0]=["human/attack_pen_ruler"]
import lib
print("== f115r: hand label",lib.I["f115r"],"| in rule-1 list",("f115r" in lib.ALL),"| stroke count",lib.R0.get("f115r",{}) and lib.R0["f115r"].get("n"))
def meas(p):
    q=lib.z(p); t=(q["inb"]>.5)&(q["box"]>=0); l=lib.lt(q["x"][t],q["y"][t]); return lib.fitw(q["th"][t]-l,q["ink"][t],np.ones(t.sum()))
print("   control f115v remeasured",meas("f115v"),"stored",F["f115v"]["text"]); m=meas("f115r"); print("   f115r measured",m); B=dict(A1); B["f115r"]=m[0]; P("ruler 1 with f115r",build(B))
sg=["f104r","f104v"]; P("sheet 2 from leaf 104 only",build(A1,drop=("f115v",))); P("sheet 6 from leaf 103 only",build(A1,drop=("f116r",))); P("sheet 6 from leaf 116 only",build(A1,drop=("f103r","f103v")))
lo=[]
for p in [p for p in A1 if int(re.findall(r"\d+",p)[0])>=103]: r=perm(build(A1,drop=(p,))); lo.append((p,round(r[0],2),round(r[1],3)))
print("leave one page out: r from",min(a[1] for a in lo),"to",max(a[1] for a in lo),"p from",min(a[2] for a in lo),"to",max(a[2] for a in lo))
print("== leave one sheet out, true places kept (r1 | r2)")
x1,x2=build(A1),build(A2)
for i in range(6):
    k=[j for j in range(6) if j!=i]; print("  without",L[i],"r %+.2f p %.3f"%perm(x1[k],k)[:2],"| r %+.2f p %.3f"%perm(x2[k],k)[:2])
print("== how much do sheets differ for any reason?")
def wob(A,sheets):
    """random-effects sd: sheet mean spread minus leaf noise"""
    M=[]
    for s in sheets:
        v=[circ(l) for l in s if l]
        if len(v)==2: M.append(v)
    M=np.array(M); c=circ(M.ravel()); M=(M-c+90)%180-90; d=(M[:,0]-M[:,1]+90)%180-90; e=np.mean(d**2)/2; mu=M[:,0]-d/2; b=np.var(mu,ddof=1); return len(M),math.sqrt(e),math.sqrt(b),math.sqrt(max(0,b-e/2))
I=lib.I
for n,A in (("ruler 1",A1),("ruler 2",A2)):
    for g,k in lib.GR.items():
        S=defaultdict(lambda:defaultdict(list))
        for p,a in A.items():
            if p in I and (I[p].get("H"),I[p].get("I"))==k: S[I[p]["Q"]+I[p].get("B","?")][re.findall(r"\d+",p)[0]].append(a)
        w=wob(A,[list(v.values()) for v in S.values()]); print(f"  {n} {g:11s} {w[0]} whole sheets; one-leaf noise {w[1]:.1f}, sd of sheet averages {w[2]:.1f}, real sheet wobble {w[3]:.1f}")
pg=np.array([(A1[f"f{f}r"]-A1[f"f{f}v"]) for l in L for f in l if f"f{f}r" in A1 and f"f{f}v" in A1]); print("  front minus back, star leaves",pg.round(1),"one-page noise %.1f"%math.sqrt(np.mean(pg**2)/2))
print("== slide size: straight line fit, end to end change")
i=np.arange(6.); q=i/5; T=2.776; RS={}
for n,x in (("ruler 1",x1),("ruler 2",x2),("ruler 1 + f115r",build(B))):
    X=np.c_[np.ones(6),q]; b=np.linalg.lstsq(X,x,rcond=None)[0]; s=math.sqrt(((x-X@b)**2).sum()/4); se=s/math.sqrt(((q-q.mean())**2).sum()); RS[n]=s
    keep=[D for D in np.arange(-60,60.1,.5) if perm(x-D*q)[1]>.05]
    print(f"  {n}: {b[1]:+.1f} deg, scatter around line {s:.1f}, 95% t range {b[1]-T*se:+.1f} to {b[1]+T*se:+.1f}; reshuffle range {min(keep):+.1f} to {max(keep):+.1f}")
print("== power, own code (noise sd of a sheet average = leaf 1.27/1.41 with wobble added)")
AP=np.array(list(itertools.permutations(range(6)))); qz=(i-i.mean())/i.std()
def pv(x): r=np.abs((x[AP]-x.mean())@qz); return np.mean(r>=abs((x-x.mean())@qz)-1e-9)
g=np.random.default_rng(11); W=(0,1.5,3,4,5,6); print("  slide  wobble:",W)
for D in (0,4,6,8,10,12,15,20,25,30): print(f"  {D:3d}   ",*["%.2f"%np.mean([pv(D*q+g.normal(0,math.hypot(.9,w),6))<=.05 for _ in range(1000)]) for w in W])
print("  chance p is ABOVE .20 ('does not support') although a slide is there")
for D in (0,4,8,10,15,20): print(f"  {D:3d}   ",*["%.2f"%np.mean([pv(D*q+g.normal(0,math.hypot(.9,w),6))>.20 for _ in range(1000)]) for w in W])
