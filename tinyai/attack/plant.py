"""Planted words again: AI and chain side by side, equal length, fair stand-ins. Two repeats."""
from ai import score; from chain import *
import sys
rng=np.random.default_rng(11); TT={k:{o:fit([s for _,s in TRAIN(k)],o) for o in(2,3)} for k in range(8)}
allw=[(n,tuple(s[a:e-1]),j==0,s[e-1]!=" ") for n,s,W in P for i,j,w,a,e in W]; LK=lambda n:meta[n].get("L")
PO=defaultdict(list)
for n,w,x,y in allw: PO[len(w),LK(n),x,y].append((n,w))
cntw=Counter(w for _,w,_,_ in allw); sg=[c for _,w,_,_ in allw for c in w]
CONF={"a":"o","o":"a","r":"s","s":"r","n":"r","k":"t","t":"k","C":"S","S":"C","e":"i","i":"e","l":"r","y":"o","d":"s","P":"T","T":"K","K":"T","p":"t","f":"k","m":"n","q":"o"}
def plant(kind,w,n,x,y):
    w=list(w)
    if kind=="random letters": return [sg[rng.integers(len(sg))] for _ in w]
    if kind=="scrambled": return [w[i] for i in rng.permutation(len(w))]
    if kind=="one letter changed": w[rng.integers(len(w))]=sg[rng.integers(len(sg))]; return w
    if kind=="look-alike slip": i=rng.integers(len(w)); w[i]=CONF.get(w[i],w[i]); return w
    if kind=="slip that gives a known word":
        o=[tuple(w[:i]+[c]+w[i+1:]) for i in range(len(w)) for c in set(sg) if c!=w[i]]; p=np.array([cntw.get(v,0) for v in o],float)
        return list(o[rng.choice(len(o),p=p/p.sum())]) if p.sum() else w
    L=LK(n); s2=sheet(n); K=PO[len(w),("B" if L=="A" else "A") if kind=="real, other style" else L,x,y]
    if not K: return w
    for _ in range(50):
        m,z=K[rng.integers(len(K))]
        if kind=="real, same picture kind and hand" and (meta[m]["I"],meta[m].get("H"))!=(meta[n]["I"],meta[n].get("H")): continue
        if sheet(m)!=s2 and list(z)!=w: return list(z)
    return w
def auc(v,y): r=rk(v); a=y.sum(); return (r[y].sum()-a*(a+1)/2)/(a*(~y).sum())
print("spot = same place, planted against the true word there. pool = planted against all untouched words of that length (3+ signs)")
for kind in("random letters","scrambled","one letter changed","look-alike slip","slip that gives a known word","real, other style","real, same style","real, same picture kind and hand"):
    Y=[];V={"AI":[],"chain2":[],"chain3":[]};O={k:[] for k in V};LN=[];nn=[];after=[]
    for rep in range(2):
        for n,s,W in P:
            if len(W)<25: continue
            pick=set(rng.choice(len(W),len(W)//25,replace=False)); t=[];S=[]
            for q,(i,j,w,a,e) in enumerate(W):
                o=list(s[a:e-1]); z=plant(kind,o,n,j==0,s[e-1]!=" ") if q in pick and len(o)>2 else o; S.append((len(t),z!=o,q in pick,a,e)); t+=z+[s[e-1]]
            B={"AI":(score(t,f"tinyai/gpu/f{f[n]}_s1.pt"),R0[n]["AI"] if rep else None)} if False else {"AI":score(t,f"tinyai/gpu/f{f[n]}_s1.pt"),**{f"chain{o}":bits(TT[f[n]][o],t,o) for o in(2,3)}}
            if rep==0 and n not in globals().setdefault("Z0",{}): Z0[n]={"AI":score(s,f"tinyai/gpu/f{f[n]}_s1.pt"),**{f"chain{o}":bits(TT[f[n]][o],s,o) for o in(2,3)}}
            for a2,ch,pk,a,e in S:
                if (pk and not ch) or e-a-1<3: continue
                Y.append(ch); LN.append(e-a-1); nn.append(n)
                for k in V: V[k].append(B[k][a2:a2+e-a].mean()); O[k].append(Z0[n][k][a:e].mean())
    Y=np.array(Y); LN=np.array(LN); r=[]
    for k in V:
        v=np.array(V[k]); o=np.array(O[k]); c=np.average([auc(v[LN==l],Y[LN==l]) for l in range(3,9)],weights=[Y[LN==l].sum() for l in range(3,9)]); th=np.quantile(v[~Y],.95)
        r.append(f"{k}: spot {100*(v[Y]>o[Y]).mean():.0f}% pool {100*c:.0f}% top5 {100*(v[Y]>th).mean():.0f}%")
    d=np.array(V["AI"])[Y]>np.array(O["AI"])[Y]; pgs=np.array(nn)[Y]; g=[str(sheet(x)) for x in pgs]; u=sorted(set(g)); g=np.array(g); bo=[np.concatenate([d[g==x] for x in rng.choice(u,len(u))]).mean() for _ in range(200)]
    print(f"{kind:34s} n {Y.sum():5d} | "+" | ".join(r),"| AI spot range",(100*np.percentile(bo,[2.5,97.5])).round(0),flush=True)
