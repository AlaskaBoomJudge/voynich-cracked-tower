import sys,glob,pickle; sys.path.insert(0,"weirdlines"); from core import *; from itertools import combinations
f=sys.argv[1]; rng=np.random.default_rng(21); L=load(f); ids=[x["id"] for x in L]; s=Txt(L); s.lucky(200,20,seed=9); print(f,"base ready",flush=True)
def sc(ch):
    M=[dict(x) for x in L]
    for i,w in ch.items(): M[i]["words"]=list(w); M[i]["brk"]=[0]*len(w)
    q=Txt(M); q.R,q.B,q.Bg=s.R,s.B,s.Bg; E=q.E(q.score()); return E,q
E0,_=sc({}); 
i=ids.index("f111v.33"); w=L[i]["words"]; an=[k for k,v in enumerate(w) if v.endswith("an")]; print("line 1 as read",E0[i,4].round(4))
for m in(1,2):
    r=[]
    for c in combinations(an,m): v=list(w); [v.__setitem__(k,v[k][:-1]+"in") for k in c]; r.append(sc({i:v})[0][i,4])
    print("line 1 with",m,"of 4 'an' read as 'ain': crowding E",np.round(r,3),flush=True)
i=ids.index("f114r.14"); w=L[i]["words"]; op=[k for k,v in enumerate(w) if "opd" in v]; pool=[v for x in L if x["g"]=="3S" and x["top"] and x["id"]!="f114r.14" for v in x["words"][1:-1] if "?" not in v]; tall=[v for v in pool if "p" in v or "P" in v]
print("line 3 as read",E0[i].round(2))
for nm,P,keep in(("3 of 4 opd words swapped for other tall-p words",tall,1),("all 4 swapped for tall-p words",tall,0),("3 of 4 swapped for any words",pool,1)):
    r=[]
    for _ in range(12): v=list(w); k=list(rng.permutation(op))[keep:]; [v.__setitem__(a,rng.choice(P)) for a in k]; r.append(sc({i:v})[0][i,5])
    print("  ",nm,": wrong-home E median %.2f, at or under 0.1 in %d of 12, at or under 1 in %d"%(np.median(r),(np.array(r)<=.1).sum(),(np.array(r)<=1).sum()),flush=True)
v=[x for k,x in enumerate(w) if k not in op]; print("   without the four words: E",sc({i:v})[0][i,5].round(2))
if f=="ZL":
    lat=re.findall(r"[a-z]+",open("recut/texts/latin_clean.txt",encoding="utf8").read().lower()); lc=[c for c,_ in Counter("".join(lat)).most_common()]
    vw=[w for x in L for w in x["words"] if "?" not in w]; vc=[c for c,_ in Counter("".join(vw)).most_common()]; vr=[w for w,_ in Counter(vw).most_common()]; lr=[w for w,_ in Counter(lat).most_common()]; wr=dict(zip(lr,vr+["?"]*len(lr)))
    pairs=[a for a,_ in Counter(w[k:k+2] for w in vw for k in range(0,len(w)-1,2)).most_common(len(lc))]
    big=[k for k,x in enumerate(L) if len(x["words"])>=6 and not x["top"] and x["g"] in("1H","2B","3S")]
    def table(kind):
        if kind=="rank": return dict(zip(lc,vc+vc))
        if kind=="random signs": return dict(zip(lc,rng.permutation(vc[:20]).tolist()+rng.choice(vc[:20],20).tolist()))
        if kind=="letters to sign pairs": return dict(zip(lc,pairs))
        if kind=="half the letters to pairs": return {c:(pairs[k] if k%2 else vc[k//2]) for k,c in enumerate(lc)}
    for kind in("rank","random signs","letters to sign pairs","half the letters to pairs","word code by frequency"):
        ix=rng.choice(big,40,replace=False); ch={}
        for k in ix:
            a=rng.integers(len(lat)-20); n=len(L[k]["words"])
            if kind[0]=="w": ch[k]=[wr.get(v,"?") for v in lat[a:a+n]]
            else: t=table(kind); ch[k]=["".join(t[c] for c in v) for v in lat[a:a+n]]
        E,_=sc(ch); E=E[ix]; print("Latin,",kind,": caught at E<=1 by any kind %.2f, by hard spelling %.2f, firm %.2f"%((E.min(1)<=1).mean(),(E[:,0]<=1).mean(),(E.min(1)<=.1).mean())," e.g."," ".join(ch[ix[0]][:6]),flush=True)
# ordinary
Q={m:pickle.load(open(f"weirdlines/res_{f}_{m}.pkl","rb")) for m in("main","wide","simple")}; ln=np.array([len(x["words"]) for x in L]); k=ids.index("f112v.27")
for m,q in Q.items(): v=np.where(ln>=8,q["E"].min(1),0); print("ordinary",f,m,"rank of f112v.27",(v>v[k]).sum()+1,"of",(ln>=8).sum(),"best:",[ids[a] for a in np.argsort(-v)[:3]])
