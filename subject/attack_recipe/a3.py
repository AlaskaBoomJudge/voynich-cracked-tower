"""Follow-ups: star list splits; calibrated test for section-own words; q-words; Takahashi (IT) reading"""
import a2
from a2 import *
from vload import Rt
from itertools import combinations
from practice import letters,slot,SH
st=[u for k,u in sorted(S3.items()) if len(u)>=100]
def undealt(U,y,c,rng):
    e=fitted(U,y); U=[cap(u,c,rng) for u in U]; return reweight(reweight(U,y,lambda w:-e[w],rng),y,lambda w:e[w],rng)
isq=lambda w:w[0]=="q"
def itread():
    D={};top=True
    for l in open(Rt+"/data/raw/voynich2vec/text16e6.evt",encoding="latin1"):
        m=re.match(r"<(f\w+)\.(\w*)\.?(\w*);H>\s*(.*)",l)
        if not m or not m[2].startswith("P"): continue
        t=re.sub(r"\{[^}]*\}","",m[4]).replace("!","").replace("%",""); q=[x for x in re.split(r"[.,\s=-]+",t) if x]; D.setdefault(m[1],[]).append(([join(x) for x in q if "*" not in x],top)); top="=" in t
    return D
IT=itread()
def ittab(h,l,kinds,key):
    D={}
    for n,L in IT.items():
        m=meta.get(n,{})
        if m.get("H")==h and m.get("L")==l and m.get("I") in kinds: D.setdefault((m["I"],key(m)),[]).extend(w for q,t in L if not t for w in q[1:-1])
    return {k:v for k,v in sorted(D.items()) if len(v)>=100}
def both(g,y,fn): return lambda r:(fn(r),y)
MK2={"R IT scribe 1 plants v jars":(lambda r:sec(ittab("1","A","HP",MIX),"H","P"),500),"R IT scribe 2 plants v bathing":(lambda r:sec(ittab("2","B","HB",SHt),"H","B"),340)}
for c in combinations(range(6),3):
    if 0 in c: MK2["R stars sheets "+"".join(str(i+1) for i in c)+" v rest"]=(lambda r,c=c:([st[i] for i in range(6) if i in c]+[st[i] for i in range(6) if i not in c],[0]*3+[1]*3),700)
for z in(.6,1.): 
    MK2[f"F q-words only: letter fake {z}"]=(lambda r,z=z:flt((letters("s2",[0]*5+[1]*5,[700]*10,r,z),[0]*5+[1]*5),isq),340)
    MK2[f"F q-words only: slot fake {z}"]=(lambda r,z=z:flt((slot("s2",[0]*5+[1]*5,[700]*10,r,z),[0]*5+[1]*5),isq),340)
MK2["F1 real, taken out and put back, NOT dealt"]=(lambda r:(lambda Uy:(undealt(*Uy,500,r),Uy[1]))(A()),500)
MK2["F2 real, taken out and put back, NOT dealt"]=(lambda r:(lambda Uy:(undealt(*Uy,340,r),Uy[1]))(B()),340)
MK2["F1 same but dealt"]=(lambda r:(lambda Uy:(selfnull(*Uy,500,r,1),Uy[1]))(A()),500)
MK2["F2 same but dealt"]=(lambda r:(lambda Uy:(selfnull(*Uy,340,r,1),Uy[1]))(B()),340)
a2.MK={k:v[0] for k,v in MK2.items()}
def j3(a): a2.MK={k:v[0] for k,v in MK2.items()}; return job(a)
if __name__=="__main__":
    from multiprocessing import Pool
    J=[(n,v[1],i) for n,v in MK2.items() for i in range(1 if n[0]=="R" else 40)]; T=defaultdict(list)
    with Pool(8) as P:
        for n,c,rep,o,p,l,k in P.imap_unordered(j3,J): T[n].append((o,p,l,k))
    for n in MK2:
        v=T[n]; o=[x[0] for x in v if x[0] is not None]
        if n[0]=="R": x=v[0]; print(f"{n:42s}",x[3],x[2],*([(1000*x[0]).round(),x[1].round(3)] if o else [])); continue
        o=np.array(o)*1000; print(f"{n:42s}",dict(Counter(x[2] for x in v)),"mean",o.mean(0).round(),"WORD 5/50/95",np.percentile(o[:,1],[5,50,95]).round())
