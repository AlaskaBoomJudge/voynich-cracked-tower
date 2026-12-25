import json,collections,numpy as np
R=[json.loads(l) for l in open("res.jsonl",encoding="utf-8")]; seen={}
for d in R: seen[(d["g"],d["n"],d["seed"])]=d
def ev(d,sol=None):
    sol=sol or d["sol"]; a,b=[{w:d["guide"][j] for w,j in zip(d["names"][k],sol[k][0][1])} for k in(0,1)]; W=[w for w in list(a)[:110] if w in b]; n=len(W); x=[a[w] for w in W]; y=[b[w] for w in W]; r=np.random.default_rng(0); o=[]
    for B in(12,4):
        z=[np.mean([x[i]==y[j] for i,j in enumerate(np.concatenate([r.permutation(np.arange(k,min(k+B,n))) for k in range(0,n,B)]))]) for _ in range(1000)]; o+=[100*np.mean(z),100*np.quantile(z,.99)]
    ag=[i for i in range(n) if x[i]==y[i]]; return len(ag),n,sum(i<10 for i in ag),o,[(W[i],x[i]) for i in ag],W
print("row | agreed | in ten commonest | luck band12 mean,99th | band4 mean,99th | exactly right")
P=collections.defaultdict(list); tot=[]
for k,d in sorted(seen.items()):
    a,n,t,o,ag,_=ev(d); P[k[:2]].append(100*a/n); r=sum(x==y for x,y in ag) if k[1][0]=="H" or k[1]=="ChGlue" else ""
    print(k[0],k[1][:36],"seed",k[2],f"| {a}/{n}={100*a/n:.0f}% | {t} |",[round(v,1) for v in o],"|",r)
    if k[1][0]=="V": tot.append((a,n,o[0]*n/100,o[2]*n/100,t))
print("\nmeans over seeds I ran:"); [print(k,[round(x,1) for x in v],round(np.mean(v),1)) for k,v in P.items()]
T=np.array(tot); print("\nVoynich pooled (my runs): agreed",T[:,0].sum(),"of",T[:,1].sum(),"expected luck12",T[:,2].sum().round(1),"luck4",T[:,3].sum().round(1),"in top10",T[:,4].sum())
print("\nbest of all seeds together (24 searches a half):")
for g,n in P:
    ds=[seen[k] for k in seen if k[:2]==(g,n)]
    if len(ds)>1:
        s=[sorted(sum([d["sol"][k] for d in ds],[]),key=lambda z:-z[0]) for k in(0,1)]; a,m,t,o,ag,_=ev(ds[0],s); print(g,n[:36],len(ds),f"seeds: {a}/{m}={100*a/m:.0f}%, top10 {t}", "right "+str(sum(x==y for x,y in ag)) if n[0]=="H" else "", "same best map found by how many seeds:",[len({d["seed"] for d in ds if abs(d["sol"][k][0][0]-s[k][0][0])<1e-6}) for k in(0,1)],"score gap of seeds' bests",[[round(d["sol"][k][0][0]-s[k][0][0]) for d in ds] for k in(0,1)])
