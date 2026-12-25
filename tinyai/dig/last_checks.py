from base import *
from scipy.stats import spearmanr
idx=defaultdict(list)
for r,d in enumerate(D): idx[d["n"]].append(r)
big=[n for n in idx if len(idx[n])>=40]; A=[n for n in big if meta[n].get("L")=="A"]
sn=np.array([np.mean([D[r]["w"][-1]=="n" for r in idx[n]]) for n in A]); a=np.array([r1[idx[n]].mean() for n in A]); b=np.array([r1[[r for r in idx[n] if D[r]["w"][-1]!="n"]].mean() for n in A])
print("style A pages",len(A),"page surprise against share of -n words",spearmanr(sn,a),"; surprise of the page's OTHER words",spearmanr(sn,b)); o=[A[i] for i in np.argsort(-b)]
print("rank among style A by all words / by words not in -n / share -n:",{n:([A[i] for i in np.argsort(-a)].index(n)+1,o.index(n)+1,round(float(sn[A.index(n)]),2)) for n in("f24v","f27v","f87v","f17r","f90r1","f53r","f96v","f3v")})
print("IT2a f27v words",sum(len(words(t)) for _,t in IT["f27v"]),"ending n",sum(w[-1]=="n" for _,t in IT["f27v"] for w,*_ in words(t)))
print("late scribe-1 plant pages f87,f90,f93,f96:",{n:round(r1[idx[n]].mean(),2) for n in big if re.match("f(87|90|93|96)",n)},"other style A plant pages mean",round(np.mean([r1[idx[n]].mean() for n in A if meta[n]["I"]=="H" and not re.match("f(87|90|93|96)",n)]),2))
import halfway2 as h2
E_=h2.go("ZL",300); hit=Counter();lk=Counter();tot=0
for n,(p,z,x,y_,m) in E_.items():
    s={i for i,(l,t,e) in enumerate(dict(PG)[n]) if t and i}
    if p>=.05 or not s: continue
    for c in(x,y_):
        if 0<c<m:
            tot+=1
            for off in(-1,0,1,2): hit[off]+=(c-off) in s; lk[off]+=np.mean([(k-off) in s for k in range(1,m)])
print("run edges",tot,"at paragraph start + k lines: seen, luck",{k:(hit[k],round(float(lk[k]),1)) for k in(-1,0,1,2)})
# the best pages in plain words
def show(n,a,b):
    L=defaultdict(list)
    for r in idx[n]: L[D[r]["i"]].append(D[r]["w"])
    ks=sorted(L); inn=[w for i in ks[a-1:b] for w in L[i]]; ou=[w for i in ks[:a-1]+ks[b:] for w in L[i]]
    T={"-dy":lambda w:w.endswith("dy"),"-in":lambda w:w[-2:]=="in","-al/-ar":lambda w:w[-2:] in("al","ar"),"-ol/-or":lambda w:w[-2:] in("ol","or"),"has t":lambda w:"t" in w,"has k":lambda w:"k" in w,"has l":lambda w:"l" in w,"ee":lambda w:"ee" in w,"qo-":lambda w:w[:2]=="qo"}
    print(n,"lines",a,"-",b,"words",len(inn),"rest",len(ou),{k:(f"{100*np.mean([f(w) for w in inn]):.0f}%",f"{100*np.mean([f(w) for w in ou]):.0f}%") for k,f in T.items()})
for x in(("f116r",3,28),("f107r",2,10),("f76v",26,40),("f86v3",3,8),("f81v",2,9)): show(*x)
