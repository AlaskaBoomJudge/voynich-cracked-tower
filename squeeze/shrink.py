"""Question 2: do spaces shrink to the right? And would that shrinking explain the joined words?"""
from groups import *
A,P=load(); rng=np.random.default_rng(2); ok=set(); lineok={}
for li,o in enumerate(A):
    if len(o["bx"])!=len(o["W"]) or any(x[3]=="|" for x in o["W"][:-1]): continue
    k=np.cumsum([0]+[len(x[0]) for x in o["W"]]); g=[abs(o["st"][k[i]]-o["bx"][i])<U for i in range(len(o["W"]))]
    e=abs(o["en"][-1]-o["bx2"][-1])<U
    if np.mean(g)>=.8 and e: lineok[li]=g
print("lines used",len(lineok),"pages",len({A[i]["p"] for i in lineok}),"of",len(A))
Q=[d for d in P if d["li"] in lineok and lineok[d["li"]][d["q"]] and (not d["cut"] or lineok[d["li"]][d["q"]+1])]
sp=[d for d in Q if d["cut"]]; [d.update(r=d["n"]-2-d["q"]) for d in sp]   # r=0: last space
L=defaultdict(list); [L[d["li"]].append(d) for d in sp]
def tab(S,name,key="r",lab="spaces from the right end"):
    # within-line: each space minus the mean of the line's middle spaces
    T=defaultdict(list)
    for li,v in S.items():
        if len(v)<6: continue
        m=[d["g"] for d in v if d["r"]>=2 and d["q"]>=1]
        if len(m)<2: continue
        for d in v: 
            k=min(d["r"],7) if key=="r" else min(d["q"],7); T[k].append((d["g"]-np.mean(m),d["g"],d["p"]))
    print(name,"by",lab)
    for k in sorted(T):
        a=np.array([x[0] for x in T[k]]); pg=defaultdict(list); [pg[x[2]].append(x[0]) for x in T[k]]; pp=list(pg.values()); B=[np.mean(np.concatenate([pp[i] for i in rng.integers(0,len(pp),len(pp))])) for _ in range(600)]
        print(f"   {k}{'+' if k==7 else ' '} n {len(a):5d} mean gap {np.mean([x[1] for x in T[k]]):.2f}  against the line's middle {a.mean():+.3f} [{np.percentile(B,2.5):+.3f} {np.percentile(B,97.5):+.3f}]")
tab(L,"ALL spaces, doubtful ones included"); tab(L,"ALL spaces","q","spaces from the left end")
tab({k:[d for d in v if d["grp"]!="f"] for k,v in L.items()},"clear spaces only")
tab({k:[d for d in v if d["c"] in "yn"] if 0 else v for k,v in L.items() if meta[A[k]["p"]].get("H")=="3"},"scribe 3, all spaces"); tab({k:v for k,v in L.items() if meta[A[k]["p"]].get("H")=="2"},"scribe 2, all spaces"); tab({k:v for k,v in L.items() if meta[A[k]["p"]].get("H")=="1"},"scribe 1, all spaces")
# same signs either side held equal: residual of last space
v=[d for d in sp if d["n"]>=6 and d["q"]>=1]; m=defaultdict(list); [m[d["c"],d["nx"]].append(d["g"]) for d in v if d["r"]>=2]; x=defaultdict(list)
for d in v:
    if len(m[d["c"],d["nx"]])>=10: x[min(d["r"],5)].append(d["g"]-np.mean(m[d["c"],d["nx"]]))
print("same two signs either side: gap against mid-line average",{k:(round(np.mean(a),3),len(a)) for k,a in sorted(x.items())})
# inside words
ins=[d for d in Q if not d["cut"]]; m=defaultdict(list); [m[d["c"],d["nx"]].append(d["g"]) for d in ins if 0<d["q"]<d["n"]-2]; x=defaultdict(list)
for d in ins:
    k=(d["c"],d["nx"])
    if len(m[k])>=10: x["last word" if d["q"]==d["n"]-1 else "word before" if d["q"]==d["n"]-2 else "first word" if d["q"]==0 else "middle"].append((d["g"]-np.mean(m[k]),d["p"]))
for k,a in x.items():
    pg=defaultdict(list); [pg[p].append(z) for z,p in a]; pp=list(pg.values()); B=[np.mean(np.concatenate([pp[i] for i in rng.integers(0,len(pp),len(pp))])) for _ in range(400)]; print("inside words, same two signs:",k,round(np.mean([z for z,_ in a]),3),np.percentile(B,[2.5,97.5]).round(3),len(a))
# sign widths
# joined or not, at equal gap, after y or n (not a first y)
J=[d for d in Q if d["c"] in "yn" and d["n"]>=4 and d["q"]>0 and (d["cut"] or d["grp"] in("a","d"))]
for d in J: d["last"]=(d["q"]==d["n"]-2) if d["cut"] else (d["q"]==d["n"]-1); d["mid"]=not d["last"]; d["joined"]=not d["cut"]
print("after y/n: joined share, middle",np.mean([d["joined"] for d in J if d["mid"]]).round(4),"last",np.mean([d["joined"] for d in J if d["last"]]).round(4),len(J))
bins=[0,.12,.2,.3,.4,.5,.6,.8,9]; print("gap size | middle: places, joined % | last: places, joined %")
for a,b in zip(bins,bins[1:]):
    M=[d["joined"] for d in J if d["mid"] and a<=d["g"]<b]; Z=[d["joined"] for d in J if d["last"] and a<=d["g"]<b]; print(f"  {a:.2f}-{b:.2f} | {len(M):5d} {100*np.mean(M) if M else 0:5.1f} | {len(Z):4d} {100*np.mean(Z) if Z else 0:5.1f}")
def predict(J):
    M=[d for d in J if d["mid"]]; Z=[d for d in J if d["last"]]; rate={}
    ix=lambda g:np.searchsorted(bins,g,side="right"); c=defaultdict(list); [c[ix(d["g"])].append(d["joined"]) for d in M]; rate={k:np.mean(v) for k,v in c.items()}
    return np.mean([d["joined"] for d in M]),np.mean([rate.get(ix(d["g"]),0) for d in Z]),np.mean([d["joined"] for d in Z])
pg=defaultdict(list); [pg[d["p"]].append(d) for d in J]; pp=list(pg.values()); B=np.array([predict([d for i in rng.integers(0,len(pp),len(pp)) for d in pp[i]]) for _ in range(1000)]); r=predict(J)
print("joined per 100 places: middle %.2f, last expected from gap size alone %.2f, last seen %.2f"%tuple(100*x for x in r)," ranges",(100*np.percentile(B,[2.5,97.5],axis=0)).round(2).T.tolist()); q=(B[:,1]-B[:,0])/(B[:,2]-B[:,0]); print("part of the excess that gap size alone gives",round((r[1]-r[0])/(r[2]-r[0]),2),np.percentile(q,[2.5,97.5]).round(2)); print("excess: seen x%.1f, from gap size x%.1f"%(r[2]/r[0],r[1]/r[0]))
# pure shrinking: take only mid-line written spaces that are narrow because of place
Mg=np.array([d["g"] for d in J if d["mid"] and d["cut"]]); Zg=np.array([d["g"] for d in J if d["last"] and d["cut"]]); print("written spaces after y/n: middle mean %.2f, last %.2f, ratio %.2f"%(Mg.mean(),Zg.mean(),Zg.mean()/Mg.mean()),"share under 0.3: %.3f %.3f"%((Mg<.3).mean(),(Zg<.3).mean()))
pickle.dump((sp,J),open("squeeze/spaces.pkl","wb"))
