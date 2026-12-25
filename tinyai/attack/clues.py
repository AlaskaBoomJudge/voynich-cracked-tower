from read3 import *
rng=np.random.default_rng(8)
def flat(X):
    o=[]
    for n,loc,w in X:
        for q,(x,g) in enumerate(w): o.append((n,loc,q,len(w),x,g))
    return o
inner=lambda w:"y" in w[1:-1] or "n" in w[:-1]
def split(w,known):   # can the word be cut into two words that are common in mid-line on other pages?
    return any(known.get(w[:i],0)>=5 and known.get(w[i:],0)>=5 for i in range(1,len(w)))
print("== clue 1, three readings")
for name in FILES:
  for join in(False,True):
    D=flat(load(name,join)); D=[d for d in D if "?" not in d[4]]
    last=[d for d in D if d[2]==d[3]-1 and d[2]>0]; mid=[d for d in D if 0<d[2]<d[3]-2 and not d[5]]; gap=[d for d in D if d[5] and d[2]>0]; first=[d for d in D if d[2]==0 and d[3]>1]
    S=sorted({str(sheet(d[0])) for d in D}); ix={s:i for i,s in enumerate(S)}
    def tab(X,f): 
        A=np.zeros((len(S),12,2))
        for d in X: A[ix[str(sheet(d[0]))],min(len(d[4]),11)]+=(f(d[4]),1)
        return A
    def rr(a,m): 
        a=a.sum(0);m=m.sum(0);k=(m[:,1]>0)&(a[:,1]>0); e=(a[k,1]*m[k,0]/m[k,1]).sum(); return a[k,0].sum(),e,a[k,0].sum()/e
    def rep(X,f):
        a,m=tab(X,f),tab(mid,f); b=[rr(a[i],m[i])[2] for i in rng.integers(len(S),size=(1000,len(S)))]; s,e,r=rr(a,m); return f"{int(s)} against {e:.0f} = {r:.1f}x ({np.percentile(b,2.5):.1f}-{np.percentile(b,97.5):.1f})"
    known=Counter(d[4] for d in D if 0<d[2]<d[3]-1); un_=lambda w:known.get(w,0)<2 and split(w,known)
    print(name,"doubtful spaces","joined" if join else "are spaces",f"| last {len(last)} mid {len(mid)}\n   inner y or n: last {rep(last,inner)}; before drawing {rep(gap,inner)}; first word {rep(first,inner)}")
    print("   only n:",rep(last,lambda w:"n" in w[:-1]),"; rare word that splits into two common ones:",rep(last,un_))
    nl=[d for d in D if 'n' in d[4][:-1]]; print("   n not final: last",sum(d[2]==d[3]-1 and d[2]>0 for d in nl),"others",sum(not(d[2]==d[3]-1 and d[2]>0) for d in nl))
    if not join:
        H=defaultdict(list)
        for d in last: H[meta[d[0]].get("H")].append(d)
        for h in "123": 
            q=[d for d in mid if meta[d[0]].get("H")==h]; print("   scribe",h,"last",round(1000*np.mean([inner(d[4]) for d in H[h]]),1),"mid",round(1000*np.mean([inner(d[4]) for d in q]),1),"per 1000",end=";")
        # what is stuck on: tail after last inner y/n
        t=Counter(); 
        for d in last:
            w=d[4]; p=[i for i,c in enumerate(w) if (c=="y" and 0<i<len(w)-1) or (c=="n" and i<len(w)-1)]
            if p: t[len(w)-1-p[-1]]+=1
        print("\n   signs after the inner y/n at line ends:",dict(sorted(t.items())),"| one-sign words per 1000: last",round(1000*np.mean([len(d[4])==1 for d in last]),1),"mid",round(1000*np.mean([len(d[4])==1 for d in mid]),1))
        # words per line and place: lines whose last word is run together vs not: number of words
        a=[d[3] for d in last if inner(d[4])]; print("   lines hit",len(a),"on",len({d[0] for d in last if inner(d[4])}),"pages")
print("== clue 2, ZL")
D=flat(load("ZL")); by=defaultdict(set)
for d in D: by[d[4]].add(sheet(d[0]))
never=lambda d:len(by[d[4]]-{sheet(d[0])})==0; ok=lambda d:not re.search("[^a-zA-Z]",d[4])
last=[d for d in D if d[2]==d[3]-1 and d[2]>0 and ok(d)]; mid=[d for d in D if 0<d[2]<d[3]-2 and ok(d)]; first=[d for d in D if d[2]==0 and d[3]>1 and ok(d)]
print("final m: last",np.mean([d[4][-1]=="m" for d in last]).round(3),"mid",np.mean([d[4][-1]=="m" for d in mid]).round(3))
for L in range(2,9): 
    f=lambda X,m:[never(d) for d in X if len(d[4])==L and (m or d[4][-1]!="m")]; print("  length",L,"found on no other sheet: last without m",round(np.mean(f(last,0)),3),len(f(last,0)),"mid",round(np.mean(f(mid,0)),3),"first",round(np.mean(f(first,0)),3))
w=lambda X:np.array([sum(len(d[4])==l for d in X) for l in range(2,9)]); W=w([d for d in last]); r=lambda X,g:[np.mean([g(d) for d in X if len(d[4])==l]) for l in range(2,9)]
ex=lambda g:(W*(np.array(r(last,g))-np.array(r(mid,g)))).sum()/W.sum()
t=ex(never); print("extra never-elsewhere share at last words, length held",round(t,3),": of it m",round(ex(lambda d:never(d) and d[4][-1]=="m")/t,2),"inner y/n",round(ex(lambda d:never(d) and d[4][-1]!="m" and inner(d[4]))/t,2),"other",round(ex(lambda d:never(d) and d[4][-1]!="m" and not inner(d[4]))/t,2))
rest=Counter(d[4][-1] for d in last if never(d) and d[4][-1]!="m" and not inner(d[4])); rm=Counter(d[4][-1] for d in mid if never(d) and d[4][-1]!="m" and not inner(d[4])); sl=sum(rest.values());sm=sum(rm.values()); print("  the 'other' ones end in (last | mid):",[(un(c),round(k/sl,2),round(rm[c]/sm,2)) for c,k in rest.most_common(9)])
print("== clue 5"); 
for name in FILES:
    D=flat(load(name)); v=[]
    for n in ORDER:
        w=[d[4] for d in D if d[0]==n]
        if len(w)>=50: v.append((round(np.mean([x[-1]=="n" for x in w]),3),n,sum(x[-1]=="n" for x in w),len(w),meta[n].get("L")))
    v.sort(); A=[x[0] for x in v if x[4]=="A"]; print(name,"lowest",v[:6],"A median",np.median(A),"A mean",np.mean(A).round(3),{x[1]:x[0] for x in v if x[1] in("f24v","f27v","f87v","f17r")})
    p=np.array(A); print("   if every style A page had the average rate, chance that some page this long has none:",round(1-np.prod([1-(1-np.mean(A))**x[3] for x in v if x[4]=="A"]),4))
import pickle; B,CH,WF,WS=pickle.load(open("tinyai/attack/base.pkl","rb")); pn=[(n,np.mean([B[n][a:e].mean() for *_,a,e in W]),np.mean([w[-1]=="n" for _,_,w,_,_ in W]),np.mean([B[n][a:e].mean() for _,_,w,a,e in W if w[-1]!="n"])) for n,s,W in P if len(W)>=40 and meta[n].get("L")=="A"]
print("style A pages",len(pn),"link surprise, share -n",round(sp([x[1] for x in pn],[x[2] for x in pn]),2),"other words only",round(sp([x[3] for x in pn],[x[2] for x in pn]),2))
print("== clue 4: readings disagree more at surprising signs"); from difflib import SequenceMatcher
for other in("IT2a","RF1b"):
    I={(n,l):" ".join(x for x,_ in w)+" " for n,l,w in load(other)}; Z=defaultdict(list)
    for n,l,w in load("ZL"): Z[n].append((l,w))
    pts=[]; m=0
    for n,s,W in P:
        L=defaultdict(list)
        for i,j,w,a,e in W: L[i].append((w,a,e))
        z=[(l,"".join(x for x,_ in w)) for l,w in Z[n]]; k=0
        for i in sorted(L):
            t="".join(w for w,_,_ in L[i]); h=[q for q in range(k,len(z)) if z[q][1]==t]
            if not h: m+=1; continue
            k=h[0]+1; b=I.get((n,z[h[0]][0]))
            if not b: continue
            a=" ".join(w for w,_,_ in L[i])+" "; o=np.concatenate([B[n][x:e] for _,x,e in L[i]]); c=np.concatenate([CH[2][n][x:e] for _,x,e in L[i]]); same=np.zeros(len(a),bool)
            for x,y,g in SequenceMatcher(None,a,b,autojunk=False).get_matching_blocks(): same[x:x+g]=True
            for q,ch in enumerate(a):
                if ch!=" " and ch in "oeyadiClkrnqtSspmTKfPgF": pts.append((o[q],not same[q],c[q]))
    v=np.array(pts,float); print(other,"lines unmatched",m,"signs",len(v),"overall",(100*v[:,1].mean()).round(2),"%; by surprise fifths:",[round(100*v[(v[:,0]>=a)&(v[:,0]<b),1].mean(),1) for a,b in((0,.5),(.5,1),(1,2),(2,4),(4,6),(6,8),(8,30))]," chain2 the same:",[round(100*v[(v[:,2]>=a)&(v[:,2]<b),1].mean(),1) for a,b in((0,.5),(.5,1),(1,2),(2,4),(4,6),(6,8),(8,30))]); y=v[:,1]>0
    for nm,cc in(("AI",0),("chain2",2)): r=rk(v[:,cc]); print("   ",nm,"points at the disputed sign over a random one",round((r[y].sum()-y.sum()*(y.sum()+1)/2)/(y.sum()*(~y).sum()),3),"share of disputed signs in its top 5%",round((v[y,cc]>=np.quantile(v[:,cc],.95)).mean(),2))
