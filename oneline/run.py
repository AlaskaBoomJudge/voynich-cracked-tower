import sys,json; sys.path[:0]=["order"]
from lib import *
g=np.random.default_rng(2); F=json.load(open("human/attack_pen_ruler/main.json")); K=json.load(open("human/attack_sheet_causes/feats.json"))
S=defaultdict(lambda:defaultdict(list)); 
for n,L in PG.items():
    m=M[n]
    if not re.match(r"f\d+[rv]\d?$",n) or not m.get("B") or not m.get("L"): continue
    q=dict(m); 
    if n=="f115r": q["H"]="3"
    S[m["Q"]+m["B"]][int(re.match(r"f(\d+)",n)[1])].append((n,[l for l,_,_ in L],q))
def C(ps):
    c=Counter()
    for _,L,_ in ps:
        for l in L:
            for w in l[1:-1]: c.update(w[i:i+2] for i in range(len(w)-1))
    return c
nw=lambda ps:sum(len(l) for _,L,_ in ps for l in L); U=[]
for k,v in S.items():
    ps=sum(v.values(),[])
    if nw(ps)<150: continue
    T=lambda x:Counter(p[2].get(x) for p in ps).most_common(1)[0][0]
    U.append(dict(k=k,fol=sorted(v),ps=ps,lv=[v[f] for f in sorted(v)],L=T("L"),H=T("H"),I=T("I"),mix=len({p[2].get("L") for p in ps})>1,n=nw(ps)))
V=sorted({x for u in U for x in C(u["ps"])}); vec=lambda c:np.sqrt(np.array([c[x] for x in V],float)/max(sum(c.values()),1))
X=np.array([vec(C(u["ps"])) for u in U]); mu=X.mean(0); W=X-mu; a,s,vt=np.linalg.svd(W,full_matrices=False); sh=s**2/sum(s**2)
name=[f"{u['L']}-{ {'H':'plants','B':'bathing','S':'stars','P':'jars'}.get(u['I'],'other '+str(u['I']))}" for u in U]; nm=np.array(name)
an=[]
for i,u in enumerate(U):
    A=X[[j for j in range(len(U)) if nm[j]=="A-plants" and j!=i]].mean(0); B=X[[j for j in range(len(U)) if nm[j]=="B-bathing" and j!=i]].mean(0); d=B-A; an.append((X[i]-A)@d/(d@d))
an=np.array(an); pc=W@vt[0]; sg=np.sign(np.corrcoef(pc,an)[0,1]); pc=pc*sg
print(len(U),"sheets; share of spread on directions 1-4:",sh[:4].round(3)); r2=lambda x,y:np.corrcoef(x,y)[0,1]; print("blind line against anchored line r %.3f"%r2(pc,an))
o=np.argsort(an); 
for i in o: print(f"{an[i]:+.2f} {pc[i]:+.3f} {name[i]:12s} label {U[i]['H']} quire {U[i]['k'][0]} leaves {U[i]['fol']} words {U[i]['n']}{' MIXED A/B' if U[i]['mix'] else ''}")
grp=np.array([u["H"]+name[i] for i,u in enumerate(U)]); rk=lambda x:np.argsort(np.argsort(x)).astype(float)
print("\nleaves of one sheet agree on place, inside group:")
A=X[nm=="A-plants"].mean(0); B=X[nm=="B-bathing"].mean(0); d=B-A
pl=lambda ps:(vec(C(ps))-A)@d/(d@d)
rows=[(grp[i],pl(u["lv"][0]),pl(u["lv"][1])) for i,u in enumerate(U) if len(u["lv"])==2 and min(nw(x) for x in u["lv"])>=60]
def inner(rows,x=1,y=2):
    q=defaultdict(list); [q[r[0]].append(r) for r in rows]; a=[];b=[]
    for v in q.values():
        if len(v)>2: a+=list(np.array([r[x] for r in v])-np.mean([r[x] for r in v])); b+=list(np.array([r[y] for r in v])-np.mean([r[y] for r in v]))
    return np.array(a),np.array(b)
for h in ["all"]+sorted(set(grp)):
    v=[r for r in rows if h in ("all",r[0])]
    if len(v)>3:
        a,b=inner(v)
        if len(a)>3: print(f"  {h:14s} n {len(a)} r {r2(a,b):+.2f}")
gp=lambda a,b:(a-b+90)%180-90
def cm(v): return np.degrees(np.angle(np.exp(2j*np.radians(np.array(v))).mean()))/2
def meas(u,f,circ=False):
    v=[f(p[0]) for p in u["ps"]]; v=[x for x in v if x is not None]; return (cm(v) if circ else np.mean(v)) if v else np.nan
ME={"pen angle":(lambda p:F[p]["text"][0] if p in F and F[p].get("text") and F[p]["text"][1]>=1.25 else None,1),"thick-thin":(lambda p:np.log(F[p]["text"][1]) if p in F and F[p].get("text") else None,0),"ink darkness":(lambda p:F[p]["dk"] if p in F and "dk" in F[p] else None,0),"stroke width":(lambda p:F[p]["ink"] if p in F and "ink" in F[p] else None,0),"writing height":(lambda p:F[p]["H"] if p in F and "H" in F[p] else None,0),"slant":(lambda p:K[p]["slant"] if p in K else None,0),"word width":(lambda p:K[p]["ww"] if p in K else None,0),"skin color (check)":(lambda p:K[p]["rb"] if p in K else None,0),"photo sharpness (check)":(lambda p:F[p]["sharp"] if p in F and "sharp" in F[p] else None,0),"page order (check)":(lambda p:float(re.match(r"f(\d+)",p)[1]),0)}
def test(pos,mask=None,N=10000):
    out={}; sim=[]; ob=[]
    for t,(f,c) in ME.items():
        y=np.array([meas(u,f,c) for u in U]); ok=np.isfinite(y)&(np.ones(len(U),bool) if mask is None else mask); q=[np.where(ok&(grp==h))[0] for h in set(grp)]; q=[i for i in q if len(i)>2]
        yy=np.zeros(len(U)); xx=np.zeros(len(U))
        for i in q: m=cm(y[i]) if c else y[i].mean(); yy[i]=gp(y[i],m) if c else y[i]-m; yy[i]-=yy[i].mean(); xx[i]=pos[i]-pos[i].mean()
        al=np.concatenate(q); r=r2(xx[al],yy[al]); z=np.zeros(N)
        for k in range(N):
            e=xx.copy()
            for i in q: e[i]=xx[g.permutation(i)]
            z[k]=r2(e[al],yy[al])
        out[t]=(r,np.mean(abs(z)>=abs(r)),len(al))
    return out
for t,p in (("anchored",an),("blind",pc)):
    print(f"\ninside groups, place on the {t} line against:"); 
    for k,v in test(p).items(): print(f"  {k:26s} r {v[0]:+.2f} p {v[1]:.3f} n {v[2]}")
print("\nranges on the anchored line:"); 
for h in sorted(set(grp)): v=an[grp==h]; print(f"  {h:16s} n {len(v)} {v.min():+.2f} to {v.max():+.2f}")
json.dump([dict(k=u["k"],fol=u["fol"],H=u["H"],g=name[i],n=u["n"],an=float(an[i]),pc=float(pc[i]),pages=[p[0] for p in u["ps"]]) for i,u in enumerate(U)],open("oneline/sheets.json","w"))
