import copy; from core import *
rng=np.random.default_rng(11); L=load("ZL"); s=Txt(L); s.lucky(100,20); print("base ready",flush=True)
lat=re.findall(r"[a-z]+",open("recut/texts/latin_clean.txt",encoding="utf8").read().lower()); lc=[c for c,_ in Counter("".join(lat)).most_common()]; vc=[c for c,_ in Counter(c for x in L for w in x["words"] for c in w if c!="?").most_common()]; mp={c:vc[min(i,len(vc)-1)] for i,c in enumerate(lc)}
byg=defaultdict(list)
for i,x in enumerate(L): byg[x["g"]].append(i)
big=[g for g in byg if len(byg[g])>=200]; signs="oeadyklrSCtin"
def alter(w): i=rng.integers(len(w)); return w[:i]+rng.choice([c for c in signs if c!=w[i]])+w[i+1:]
def do(kind,x,i):
    w=x["words"]; n=len(w)
    if kind=="Latin letters mapped": a=rng.integers(len(lat)-20); return ["".join(mp[c] for c in v) for v in lat[a:a+n]]
    if kind=="other group's line":
        g=rng.choice([g for g in big if g[0]!=x["g"][0]]); q=[j for j in byg[g] if len(L[j]["words"])>=n and not L[j]["top"]] or byg[g]; j=rng.choice(q); MOVE.append((j,w)); return L[j]["words"][:n]
    if kind=="one word five times": k=rng.integers(0,max(1,n-4)); return (w[:k]+[w[k]]*5+w[k+5:])[:max(n,5)]
    if kind in("exact copy","copy, 1 in 3 altered"):
        q=[j for j in range(len(L)) if len(L[j]["words"])>=n and j!=i and "?" not in " ".join(L[j]["words"])]; c=L[rng.choice(q)]["words"][:n]; return c if kind=="exact copy" else [alter(v) if rng.random()<1/3 else v for v in c]
    if kind=="one word three times": k=rng.integers(0,n-2); return w[:k]+[w[k]]*3+w[k+3:]
    if kind=="line backwards": return w[::-1]
    if kind=="half the words share an ending":
        e=rng.choice(["ol","ar","aiin","am","os","dy"]); k=set(rng.choice(n,(n+1)//2,replace=False)); return [(v[:-2] if len(v)>3 else v[:1])+e if j in k else v for j,v in enumerate(w)]
MOVE=[]
exp={"Latin letters mapped":"a","other group's line":"f","exact copy":"g","copy, 1 in 3 altered":"g","one word three times":"c","one word five times":"c","line backwards":"d","half the words share an ending":"e"}
for kind,k in exp.items():
    ix=rng.choice([i for i in range(len(L)) if L[i]["g"] in big and not L[i]["top"] and len(L[i]["words"])>=6],40,replace=False); M=[dict(x) for x in L]
    for i in ix: M[i]["words"]=list(do(kind,L[i],i)); M[i]["brk"]=[0]*len(M[i]["words"])
    for j,w in MOVE:
        if j not in ix: M[j]['words']=(list(w)*3)[:len(M[j]['words'])] if len(w)<len(M[j]['words']) else list(w)
        if len(M[j]['brk'])!=len(M[j]['words']): M[j]['brk']=[0]*len(M[j]['words'])
    MOVE.clear(); q=Txt(M); q.R,q.B,q.Bg=s.R,s.B,s.Bg; E=q.E(q.score())[ix]; z=KINDS.index(k)
    print(f"{kind:32s} own kind {k}: E<=1 {np.mean(E[:,z]<=1):.2f} E<=.1 {np.mean(E[:,z]<=.1):.2f} | any kind E<=1 {np.mean(E.min(1)<=1):.2f} E<=.1 {np.mean(E.min(1)<=.1):.2f} | by kind at 1",(E<=1).mean(0).round(2),flush=True)
