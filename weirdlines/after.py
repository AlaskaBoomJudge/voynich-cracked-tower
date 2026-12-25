import pickle; from core import *; from firm import *
Z,I=get(); mp=pickle.load(open("weirdlines/match.pkl","rb")); n=len(Z["L"])
def firm(A,B): F=np.full_like(A["E"],np.inf); F[list(mp)]=np.maximum(A["E"][list(mp)],B["E"][list(mp.values())]); return F
F=firm(Z,I); Fs={m:firm(*get(m)) for m in("wide","simple")}
o=np.argsort(F.min(1))
print("STEADINESS of top 20"); 
for i in o[:20]: k=F[i].argmin(); print(Z["L"][i]["id"],KINDS[k],"%.2g"%F[i,k],"wide %.2g"%Fs["wide"][i,k],"simple %.2g"%Fs["simple"][i,k])
print("both readings E<=1",(F<=1).sum(0),"wide",(Fs["wide"]<=1).sum(0),"simple",(Fs["simple"]<=1).sum(0))
L=Z["L"]; W=[len(x["words"]) for x in L]
# patterns among lines at E<=1 in both
S=np.where(F.min(1)<=1)[0]; print("\nPATTERNS, lines at E<=1:",len(S),[L[i]["id"] for i in S]); S5=np.where(F.min(1)<=.1)[0]
rng=np.random.default_rng(2); sheet_=lambda q:len({L[i]["sh"] for i in q}); 
np_=defaultdict(int)
for x in L: np_[x["page"]]+=1
feat={"paragraph top line":[x["top"] for x in L],"last line of paragraph":[x["end"] for x in L],"line 2":[x["pos"]==2 for x in L],"drawing break in line":[sum(x["brk"])>0 for x in L],"scribe 1":[x["g"][0]=="1" for x in L],"scribe 2":[x["g"][0]=="2" for x in L],"scribe 3":[x["g"][0]=="3" for x in L],"pages f108/f111/f113/f114":[x["page"][:4] in("f108","f111","f113","f114") for x in L]}
R=np.array([rng.choice(n,len(S),replace=False) for _ in range(2000)])
for k,v in feat.items(): v=np.array(v); c=v[S].sum(); r=v[R].sum(1); print(f"  {k}: {c} of {len(S)}, luck {r.mean():.1f}, p up {np.mean(r>=c):.3f} down {np.mean(r<=c):.3f}")
g=np.array([x["g"] for x in L]); idx={q:np.where(g==q)[0] for q in set(g)}; near_=lambda q:np.median([min(abs(a-b) for b in q if b!=a) for a in q]); pg=lambda q:len(q)-len({L[i]["page"] for i in q}); RR=[np.concatenate([rng.choice(idx[q],c,replace=False) for q,c in Counter(g[S]).items()]) for _ in range(2000)]
print("  median distance to nearest strange line",near_(S),"luck",np.mean([near_(q) for q in RR]).round(1),"p",np.mean([near_(q)<=near_(S) for q in RR])); print("  extra lines sharing a page",pg(S),"luck",np.mean([pg(q) for q in RR]).round(2),"p",np.mean([pg(q)>=pg(S) for q in RR]))
# ordinary
print("\nORDINARY"); m=np.array([(W[i]>=8) and i in mp for i in range(n)]); q=np.zeros(n); 
for i,j in mp.items(): q[i]=min(Z["E"][i].min(),I["E"][j].min())
for i in np.argsort(-np.where(m,q,0))[:6]: print(L[i]["id"],L[i]["g"]," ".join(L[i]["words"]),q[i].round(0),"IT"," ".join(I["L"][mp[i]]["words"]))
# LATER: runs
print("\nLATER runs of the same word three or more in a row")
for f,Q in(("ZL",Z),("IT",I)):
    for x in Q["L"]:
        w=x["words"]; k=0
        while k<len(w):
            e=k
            while e+1<len(w) and w[e+1]==w[k]: e+=1
            if e-k>=2: print(f,x["id"],w[k],e-k+1)
            k=e+1
