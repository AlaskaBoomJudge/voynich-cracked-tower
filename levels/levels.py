import sys,re,json,unicodedata,glob; sys.path.insert(0,"pixels")
from dig import *
rng=np.random.default_rng(11); M=8800; W=250
def norm(t): return re.findall(r"[^\W\d_]+","".join(c for c in unicodedata.normalize("NFD",t.lower()) if not unicodedata.combining(c)))
def rd2(p,skip=.2): w=norm(open(p,encoding="utf8",errors="ignore").read()); i=int(skip*(len(w)-M)); return w[max(0,i):max(0,i)+M]
B="data/raw/medieval_books/"; T={}
for n,p in (("Latin herbal",B+"latin_herbarium_egerton747.txt"),("Latin stars",B+"latin_michael_scot_liber_introductorius.txt"),("Latin medicine",B+"latin_platearius_practica.txt"),("Italian",B+"italianmed_crescenzi_libro_sesto_orti_erbe_volgarizzamento.txt"),("Castilian stones",B+"castilian_lapidario_alfonso_x.txt"),("Castilian medicine",B+"castilian_sevillana_medicina.txt"),("German","data/raw/rt2026/lm_german.txt"),("Old Turkish","data/raw/old_turkish/turkish_dede_korkut_dresden.txt")): T[n]=rd2(p)
LANG=list(T)
def voy(ks):
    return [w for n,L in PG if (meta.get(n,{}).get("H") or "x") in ks for l in L if not l[1] for w in l[0]][:M]
T["VOYNICH A (scribe 1)"]=voy("1"); T["VOYNICH B (scribe 2)"]=voy("2"); T["VOYNICH B (scribe 3)"]=voy("3")
L0=T["Latin herbal"]; a,b=["qo","o","ch","d","sh","y","ot","k"],["y","dy","in","ol","ar","s","am","r"]; T["hidden: Latin in the middles"]=[x+w+y for w,x,y in zip(L0,rng.choice(a,M,p=np.array([8,7,6,5,4,3,2,1])/36),rng.choice(b,M,p=np.array([8,7,6,5,4,3,2,1])/36))]
q=[]; 
for w in rd2(B+"latin_platearius_practica.txt",.5): 
    if len(w)<2: q+=[w,"_"]
    else: h=len(w)//2; q+=[w[:h],w[h:]]
T["hidden: Latin in the pairs"]=q[:M]
v=T["VOYNICH B (scribe 3)"]; s="".join(x+" " for x in v); ch=defaultdict(Counter) if "defaultdict" in globals() else None
if ch is None:
    from collections import defaultdict; ch=defaultdict(Counter)
for i in range(2,len(s)): ch[s[i-2:i]][s[i]]+=1
o=s[:2]
while o.count(" ")<M+2: c=ch[o[-2:]]; k=list(c); p=np.array(list(c.values()),float); o+=k[rng.choice(len(k),p=p/p.sum())]
T["fake: letter chain"]=o.split()[:M]; T["fake: Voynich words dealt out"]=list(rng.permutation(v))
for n,p in (("fake: self-copying","data/raw/rt2026/data__controls__selfcitation__selfcite_seed1.txt"),): T[n]=[w.replace("cth","T").replace("ckh","K").replace("cph","P").replace("cfh","F").replace("ch","C").replace("sh","S") for w in norm(open(p,encoding="utf8").read())][:M]
def edges(ws): # beginnings and endings learned from the text itself, same rule for every text: longest common edge of 1-3 signs
    f=Counter(); g=Counter(); n=len(ws)
    for w in ws:
        for k in (1,2,3):
            if len(w)>k: f[w[:k]]+=1; g[w[-k:]]+=1
    P={x for x,c in f.items() if c>=n*.02}; S={x for x,c in g.items() if c>=n*.02}
    def c(w):
        i=max([k for k in (1,2,3) if len(w)>k and w[:k] in P] or [0]); r=w[i:]; j=max([k for k in (1,2,3) if len(r)>k and r[-k:] in S] or [0]); return w[:i],r[:len(r)-j],r[len(r)-j:] if j else ""
    return {w:c(w) for w in set(ws)}
LV=["single signs","sign pairs","beginnings","middles","endings","minus beginning","minus ending","whole words","word pairs"]
def layers(ws):
    e=edges(ws); p=[e[w] for w in ws]; s=list("".join(ws)); return dict(zip(LV,[s[:M],[s[i]+s[i+1] for i in range(0,min(len(s)-1,2*M),2)],[x[0] or "-" for x in p],[x[1] for x in p],[x[2] or "-" for x in p],[x[1]+x[2] for x in p],[x[0]+x[1] for x in p],ws,[ws[i]+" "+ws[i+1] for i in range(0,len(ws)-1,2)]]))
def zipf(u):
    c=np.array(sorted(Counter(u).values(),reverse=True),float); n=c.sum(); e=[0,1,3,10,30,100,300,1000]; return [np.log(c[i:j].sum()/n+.003) for i,j in zip(e,e[1:])]+[np.log((c==1).sum()/n+.003),np.log(len(c)/n+.003)]
def maps(u,k=120):
    top=[w for w,_ in Counter(u).most_common(k)]; ix={w:i for i,w in enumerate(top)}; x=np.array([ix.get(w,-1) for w in u]); step=W if len(u)>5000 else W//2; blk=np.arange(len(x))//step
    def pm(sel,x):
        m=np.zeros((len(top),len(top))); i=np.where((blk[:-1]==blk[1:])&sel[blk[:-1]]&(x[:-1]>=0)&(x[1:]>=0))[0]; np.add.at(m,(x[i],x[i+1]),1); r=m.sum(1,keepdims=True)*m.sum(0,keepdims=True)/max(1,m.sum()); return (m-r)/np.sqrt(r+.5)
    ev=np.arange(blk[-1]+1)%2==0; al=ev|True
    def one(x): A,B,C=pm(ev,x),pm(~ev,x),pm(al,x); s=np.linalg.svd(C,compute_uv=False); return np.nan_to_num(np.corrcoef(A.ravel(),B.ravel())[0,1]),s[:10]
    r,s=one(x); s=np.pad(s,(0,max(0,10-len(s)))); z=[]
    for _ in range(8):
        y=x.copy()
        for g in range(blk[-1]+1): i=np.where(blk==g)[0]; y[i]=y[rng.permutation(i)]
        z.append(one(y))
    s0=np.mean([np.pad(q[1],(0,max(0,10-len(q[1])))) for q in z],0); return [4*np.nan_to_num(r-np.mean([q[0] for q in z]))]+list(np.log((s+.1)/(s0+.1))[[0,1,2,4,9]])
FP={t:{l:np.array(zipf(u)+maps(u)) for l,u in layers(ws).items()} for t,ws in T.items()}; print({t:len(w) for t,w in T.items()},flush=True)
def dist(t,use):
    R=np.array([FP[l]["whole words"] for l in LANG if l!=t]); m,s=R.mean(0),np.maximum(R.std(0),.08); return [np.sqrt((((FP[t][l]-m)/s)[use]**2).mean()) for l in LV]
Z=slice(0,9);Mp=slice(9,15);A=slice(0,15); D={}
for nm,use in(("ZIPF",Z),("NEIGHBOUR MAP",Mp),("BOTH",A)):
    D[nm]={t:dist(t,use) for t in T}; print("\n"+nm+": distance from real-language words (about 1 = just like them)\n"+" "*32+" ".join(f"{l[:9]:>9s}" for l in LV))
    for t in T: d=D[nm][t]; print(f"{t:32s}"+" ".join(f"{x:9.1f}" for x in d)+"   nearest: "+LV[int(np.argmin(d))],flush=True)
    print("languages whose whole words come nearest:",sum(LV[int(np.argmin(D[nm][t]))]=="whole words" for t in LANG),"of",len(LANG))
print("\nmap that returns on the other half of the pages (x4, shuffled taken off)"); 
for t in T: print(f"{t:32s}"+" ".join(f"{FP[t][l][9]:9.2f}" for l in LV))
json.dump(dict(D=D,LV=LV,T=list(T),LANG=LANG,curves={t:{l:sorted(Counter(u).values(),reverse=True) for l,u in layers(ws).items()} for t,ws in T.items()}),open("levels/levels.json","w"))
