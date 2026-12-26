import json,numpy as np
from collections import Counter
FREE={"A":dict(t=.5,r=.3,q=.5,g=.21,x=.12),"B":dict(r=.5,t=.3,g=.5,f=.21,h=.12),"V":dict(d=.5,y=.3,s=.5,n=.12)}
NEW=dict(zip("abcdefghilmnopqrstux","ABCDEFGHILMNOPQRSTUX")); NV=dict(d="0",y="1",s="2",n="3",e="4",o="5",a="6")
K={"A":dict(bound="u",page="d",end="s",first="p",shared="mn",line="c"),"B":dict(bound="a",page="n",end="m",first="d",shared="cl",line="p"),"V":dict(bound="o",page="a",end="",first="e",shared="",line="")}
for T in "ABV":
    j=json.load(open("tinyai/%s.json"%("zl" if T=="V" else "latin"))); r=np.random.default_rng(ord(T)); N=NV if T=="V" else NEW; k=K[T]; C=Counter(); F=FREE[T]
    allw=[w for _,L in j["PG"] for l,_,_ in L for w in l]; prev=Counter(a for w in allw for a,b in zip([" "]+list(w),w) if b==k["bound"]); low=set(); s=0
    for c in sorted(prev,key=lambda c:r.random()):   # low set: random previous signs, about 40% of cases
        if s+prev[c]<=.45*sum(prev.values()): low.add(c); s+=prev[c]
    PG=[]
    for n,L in j["PG"]:
        q=r.beta(.7,.7); M=[]
        for l,t,e in L:
            l2=[]
            for wi,w in enumerate(l):
                o=[]
                for i,c in enumerate(w):
                    p=" " if i==0 else w[i-1]; x=c
                    if c in F and r.random()<F[c]: x=N[c]
                    elif c==k["bound"] and r.random()<(.09 if p in low else .40): x=N[c]
                    elif c==k["page"] and r.random()<q: x=N[c]
                    elif c==k["end"] and i==len(w)-1: x=N[c]
                    elif c==k["first"] and t: x=N[c]
                    elif c in k["shared"] and k["shared"] and t and r.random()<.3: x="W"
                    elif c==k["line"] and wi==0 and i==0: x=N[c]
                    o.append(x)
                l2.append("".join(o) if isinstance(w,str) else o)
            M.append([l2,t,e])
        PG.append([n,M])
    for _,L in PG:
        for l,_,_ in L:
            for w in l: C.update(w)
    pl=[[c,N[c],"free %d/%d"%(round(100-100*f),round(100*f)),C[c],C[N[c]]] for c,f in F.items()]+[[k[z],N[k[z]],z,C[k[z]],C[N[k[z]]]] for z in("bound","page","end","first","line") if k[z]]+[[c,"W","shared",C[c],C["W"]] for c in k["shared"]]
    json.dump(dict(PG=PG,meta=j["meta"],plants=pl,low=sorted(low)),open(f"twins/ai/tw{T}.json","w")); print(T,"low",low); [print("  ",*p) for p in pl]
