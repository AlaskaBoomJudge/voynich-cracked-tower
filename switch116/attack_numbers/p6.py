"""do fakes make such a switch"""
from base import *; import glob
P=read(); star=[p for p in P if re.match("f1(0[3-8]|1[1-6])",p) and P[p]["meta"].get("L")=="B"]
def load(f):
    T=[];cur=None
    for l in open(f,encoding="utf8"):
        l=l.strip()
        if l.startswith("@text"): T.append(OrderedDict())
        elif l.startswith("@page"): cur=l.split()[1]; T[-1][cur]=[]
        elif l[:2] in("P ","L ") and T and cur: T[-1][cur].append([w for w in re.split(r"[ .,]+",enc(l[2:])) if w])
    return T
def mx(L,f):
    Z=tab(L,f); return float(Gc(Z).max()) if len(Z)>=12 else 0.
for a in("B","A"):
    ps=star if a=="B" else [p for p in P if P[p]["meta"].get("L")=="A"]
    r=[mx(P[p]["L"],kt) for p in ps]; e=[mx(P[p]["L"],ed) for p in ps]; print("REAL",a,len(ps),"pages k/t",[round(x,1) for x in sorted(r)[::-1][:3]],"mean %.2f"%np.mean([x for x in r if x]),"edy/ey",[round(x,1) for x in sorted(e)[::-1][:3]],"mean %.2f"%np.mean([x for x in e if x]))
    F=defaultdict(list)
    for g in("battle/texts/*.%s?.txt","battle/round2/texts/*.%s?.txt","astra_llm/entries/*.%s?.txt"):
        for f in sorted(glob.glob(os.path.join(R,g%a))): F[os.path.basename(f).split(".")[0]+(" (astra)" if "entries" in f else "")].append(f)
    for nm,fs in F.items():
        k=[];e=[];sec=[];both=0; m116=[]
        for f in fs:
            try: T=load(f)
            except Exception as x: print(nm,"unreadable",x); continue
            for t in T:
                v=[]
                for p,L in t.items():
                    if len(L)<12: continue
                    A,B=mx(L,kt),mx(L,ed); k.append(A); e.append(B); v.append(A)
                    if len(L)>=12 and np.minimum(Gc(tab(L,kt)),Gc(tab(L,ed))).max()>=28.9: both+=1
                    if p=="f116r": m116.append(A)
                if v: sec.append(max(v))
        if not k: print("  ",nm,"no page layout"); continue
        k=np.array(k);e=np.array(e); print(f"   {nm:44s} pages {len(k):5d} k/t mean {k.mean():.2f} largest {k.max():.1f} pages>=41.9 {(k>=41.9).sum()} >=20 {(k>=20).sum()} | edy/ey mean {e.mean():.2f} largest {e.max():.1f} >=28.9 {(e>=28.9).sum()} | both in one cut {both} | half-section max mean {np.mean(sec):.1f} | on 116r layout largest {max(m116) if m116 else 0:.1f}")
