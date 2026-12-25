"""Ciphers of PROTOCOL.md"""
import os,sys; H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,os.path.join(H,"..","joinfree"))
import sys as _s; from jftexts import *
import re,unicodedata
CV=collections.Counter(fl(V)); TV=[w for w,_ in CV.most_common()]
SR={l:"".join(c for c in unicodedata.normalize("NFD"," ".join(fl(TX(f"{l}_clean"))).lower()) if c.isalpha()) for l in("latin","italian","german")}
def units(l,kind,N):
    s=SR[l]
    if kind[0]=="L": return list(s[:N])
    if kind=="P": return [s[i:i+2] for i in range(0,2*N,2) if len(s[i:i+2])==2]
    w=[y for x in fl(TX(f"{l}_clean")) for y in re.findall(r"[^aeiouyäöü]*[aeiouyäöü]+(?:[^aeiouyäöü]+$)?|[^aeiouyäöü]+$","".join(c for c in x.lower() if c.isalpha()))]
    top={x for x,_ in collections.Counter(w).most_common(400)}; o=[]
    for x in w: o+= [x] if x in top else list(x)
    return o[:N]
def cipher(u,st,seed,nulls=0.,lay=V):
    """every Voynich word belongs to one unit; unit shares follow unit frequency; pick by frequency x join^st"""
    r=random.Random(seed); c=collections.Counter(u); n=len(u); ks=list(c); tot=sum(CV.values()); need={k:c[k]/n*(1-nulls) for k in ks}
    if nulls: need["\0"]=nulls
    have=dict.fromkeys(need,0.); own={k:[] for k in need}; T=TV[:]
    for w in T:  # commonest first, to a unit drawn by what it still lacks
        k=r.choices(list(need),[max(need[k]-have[k],1e-9) for k in need])[0]; own[k].append(w); have[k]+=CV[w]/tot
    for k in need:
        if not own[k]: g=max(own,key=lambda z:len(own[z])); own[k].append(own[g].pop())
    it=iter(u); O=[]
    for x in lay:
        o=[]
        for _ in x:
            if nulls and r.random()<nulls: k="\0"
            else:
                k=next(it,None)
                if k is None: break
            g=own[k]; o.append(r.choices(g,[CV[z]*(PM(o[-1],z)**st if o else 1) for z in g])[0])
        if o: O.append(o)
    back={w:k for k,g in own.items() for w in g}; assert sum(map(len,own.values()))==len(back); d=[back[w] for w in fl(O) if back[w]!="\0"]; assert d==list(u[:len(d)]); return O
