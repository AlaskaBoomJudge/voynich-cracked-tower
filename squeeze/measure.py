from eye_scores import *; from groups import *
from scipy import stats
K=json.load(open("squeeze/eye_keys.json")); A,P=load(); D={(d["p"],d["loc"],d["j"]):d for d in P}; rng=np.random.default_rng(1)
W=[tuple(k) for k in K["where"]]; bad={W[60*(s-1)+n-1] for s,v in BAD.items() for n in v}; b=[tuple(k) for k in K["blind"]]; eye=dict(zip(b,BLIND))
blindX={k for k in b if eye[k]=="X"}; both=[k for k in b]; print("blind X and named-sheet bad agree:",np.mean([(k in bad)==(k in blindX) for k in both]),"only blind",len(blindX-bad),"only named",len([k for k in both if k in bad and k not in blindX]))
drop=bad|blindX; C=[D[k] for k in W if k not in drop]; print("places dropped",{g:(sum(k in drop for k in W if D[k]["grp"]==g),sum(D[k]["grp"]==g for k in W)) for g in("a","d","d2","b","c")})
def boot(f,V,n=2000):
    pg=sorted({d["p"] for d in V}); by=defaultdict(list); [by[d["p"]].append(d) for d in V]; o=[]
    for _ in range(n):
        v=[d for i in rng.integers(0,len(pg),len(pg)) for d in by[pg[i]]]
        try: o.append(f(v))
        except Exception: pass
    return np.nanpercentile(np.array(o,float),[2.5,97.5],axis=0)
G=lambda V,g,c="yn":np.array([d["g"] for d in V if d["grp"] in g.split() and d["c"] in c])
eg=[d for d in P if d["grp"]=="e" and d["g"]>=.04]; print("e not touching",len(eg),"median",round(np.median([d["g"] for d in eg]),2),"mean",round(np.mean([d["g"] for d in eg]),2))
print("group  n pages  median  mean [range over pages]  touching  10-90%")
for g in("a","d","d2","c","b"):
    v=G(C,g); lo=boot(lambda V:G(V,g).mean(),C); print(f"{g:3s} {len(v):4d} {len({d['p'] for d in C if d['grp']==g}):4d}  {np.median(v):.2f}  {v.mean():.2f} {lo.round(2)}  {np.mean(v<.04):.2f}  {np.percentile(v,10):.2f}-{np.percentile(v,90):.2f}")
    print("      after y",G(C,g,"y").mean().round(2),len(G(C,g,"y")),"after n",(G(C,g,"n").mean().round(2),len(G(C,g,"n"))) if len(G(C,g,"n")) else None)
def scale(V):
    s=[];w=[]
    for c in "yn":
        a,d,z=G(V,"a",c),G(V,"d",c),G(V,"c",c)
        if len(a) and len(d) and len(z): s.append((a.mean()-d.mean())/(z.mean()-d.mean())); w.append(len(a))
    return np.average(s,weights=w)
print("QUESTION 1: scale 0 = inside mid-line words, 1 = last spaces:",round(scale(C),2),boot(scale,C).round(2))
def scy(V,c="y"): a,d,z=G(V,"a",c),G(V,"d",c),G(V,"c",c); return (a.mean()-d.mean())/(z.mean()-d.mean())
print("  y only",round(scy(C),2),boot(scy,C).round(2))
cls=lambda x:"kt" if x in "ktpfKTPF" else "ch" if x in "CS" else x if x in "do" else "rs" if x in "rs" else "oth"
def reg(V,groups=("a","c")):
    V=[d for d in V if d["grp"] in("a","c","d")]; nx=sorted({cls(d["nx"]) for d in V})[1:]; X=np.array([[1,d["grp"]=="a",d["grp"]=="c",d["c"]=="n"]+[cls(d["nx"])==k for k in nx] for d in V],float); y=np.array([d["g"] for d in V]); r=np.linalg.lstsq(X,y,rcond=None)[0]; return r[1]/r[2],r[1],r[2]
print("  same next sign held equal: scale, a-d, c-d",np.round(reg(C),2),boot(reg,C).round(2).tolist()); print("  next signs",{g:Counter(cls(d["nx"]) for d in C if d["grp"]==g).most_common() for g in "adc"})
for g in "adcb":
    v=[(D[k],eye[k]) for k in b if k not in drop and D[k]["grp"]==g]; e=[x for _,x in v]; print("eye",g,len(e),"tight %.2f in between %.2f space %.2f"%tuple(np.mean([x==t for x in e]) for t in "012"))
E=[dict(D[k],e=int(eye[k])) for k in b if k not in drop]; f=lambda V:np.mean([d["e"]>0 for d in V if d["grp"]=="a"])-np.mean([d["e"]>0 for d in V if d["grp"]=="d"]); print("eye: not tight, a minus d",round(f(E),2),boot(f,E).round(2)); sc=lambda V:(lambda m:(m["a"]-m["d"])/(m["c"]-m["d"]))({g:np.mean([d["e"] for d in V if d["grp"]==g]) for g in "adc"}); print("eye scale",round(sc(E),2),boot(sc,E).round(2)); print("eye against code rank link",stats.spearmanr([d["g"] for d in E],[d["e"] for d in E])[0].round(2))
for g in "ad":
    v=[d["e"] for d in E if d["grp"]==g and d["c"]=="y"]; w=[d["e"] for d in E if d["grp"]==g and d["c"]=="n"]; print("  eye",g,"after y not tight",np.mean(np.array(v)>0).round(2),len(v),"after n",np.mean(np.array(w)>0).round(2) if w else None,len(w))
    for t in("1 sign","2+ signs"): u=[d["e"]>0 for d in E if d["grp"]==g and (len(d["tail"])==1)==(t=="1 sign")]; print("     tail",t,"not tight",np.mean(u).round(2) if u else None,len(u),"code gap",np.mean([d["g"] for d in C if d["grp"]==g and (len(d["tail"])==1)==(t=="1 sign")]).round(2))
pm=defaultdict(list); [pm[d["p"]].append(d["g"]) for d in C if d["grp"]=="a"]; print("a by page (3 or more):",{p:(len(v),round(np.mean(v),2)) for p,v in pm.items() if len(v)>=3}); pickle.dump((C,E),open("squeeze/checked.pkl","wb"))
for th in("glo","ghi"): V=[dict(d,g=d[th]) for d in C]; print("other way of reading (glo, ghi in regap.py)",th,round(scale(V),2),"means",{g:G(V,g).mean().round(2) for g in("a","d","c","b")})
V=[d for d in C if d["kind"]=="native"]; print("full-size photos only",round(scale(V),2),len([d for d in V if d["grp"]=="a"]))
for h in "123": V=[d for d in C if meta[d["p"]].get("H")==h]; print("scribe",h,{g:(len(G(V,g)),G(V,g).mean().round(2)) for g in "adcb"})
