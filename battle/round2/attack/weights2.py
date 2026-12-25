"""Do the two boards depend on how tests are weighed? From the battle's saved single measures (judge1_main.pkl); marks computed again here."""
import pickle,json,math,sys; from pathlib import Path; from collections import defaultdict; import numpy as np
H=Path(__file__).resolve().parent; RU,M=pickle.load(open(H.parent/"judge1_main.pkl","rb")); TE={int(k):v for k,v in json.load(open(H.parents[1]/"tests.json",encoding="utf8")).items()}
ONE={"join_kind":-1,"pairs_js":1,"first_js":1,"last_js":1,"par_js":1}; RS=("A1","A2","B1","B2"); LS=("Markelov","Quadrada","Beyer","SachekDenis"); ID=["skribe","drift","echo","big","stream","e3","markelov","markelov_rep","chain","syll","shuffled"]
OWN={"skribe":"Quadrada","e3":"Beyer","syll":"SachekDenis","markelov":"Markelov","markelov_rep":"Markelov"}
def mark(k,v,r,f=lambda a:min(1,max(0,(4-a)/3))):
    if v is None or not math.isfinite(v): return 0.
    z=(v-RU[r][k][0])/RU[r][k][1]
    if k[0]=="Round one" and k[1] in ONE and z*ONE[k[1]]<0: z=0
    return f(abs(z))
def tab(f): return {(i,r):{k:np.array([mark(k,m.get(k),r,f) for m in M[i,r]]) for k in RU[r]} for i in ID for r in RS}
g=np.random.default_rng(1); D=tab(lambda a:min(1,max(0,(4-a)/3))); m1={(i,r):{k:v.mean() for k,v in d.items()} for (i,r),d in D.items()}
KD={i:np.array([np.mean([np.mean([m1[i,r]["Round one",t] for t in TE[k]]) for r in RS]) for k in range(1,8)]) for i in ID}
print("my own marks, 34 tests:",{i:round(100*KD[i].mean(),1) for i in ID})
W=g.dirichlet(np.ones(7),4000); T={i:W@KD[i] for i in ID}; first=np.array([max(ID,key=lambda i:T[i][b]) for b in range(4000)]); print("random weights for the seven kinds, first place:",{i:round(100*np.mean(first==i),1) for i in ID if (first==i).any()})
def draw(i,pick,kinds,txt): return np.mean([np.mean([np.mean([D[i,r]["Round one",t][txt[r]].mean() for t in pick[k]]) for k in kinds]) for r in RS])
for nm,ks in (("all seven kinds",list(range(1,8))),("without paragraph tops",[1,2,3,4,5,7]),("without paragraph tops and page to page",[1,2,3,4,5])):
    w=[0,0]; n=600
    for _ in range(n):
        p={k:g.choice(TE[k],len(TE[k])) for k in ks}; q=list(g.choice(ks,len(ks))); t={r:g.integers(40,size=40) for r in RS}; a,b,c=draw("skribe",p,q,t),draw("drift",p,q,t),draw("echo",p,q,t); w[0]+=a>b; w[1]+=a>max(b,c)
    print(f"redrawing tests AND kinds AND texts, {nm}: skribe {100*np.mean([KD['skribe'][k-1] for k in ks]):.0f}, drift {100*np.mean([KD['drift'][k-1] for k in ks]):.0f}; skribe ahead of drift {100*w[0]/n:.0f}%, ahead of both drift and echo {100*w[1]/n:.0f}%")
print("skribe minus drift by kind:",(100*(KD["skribe"]-KD["drift"])).round(0))
def lists(D_): return {i:{l:100*np.mean([np.mean([D_[i,r][k].mean() for k in RU[r] if k[0]==l]) for r in RS]) for l in LS} for i in ID}
def ranks(L,ls,ids=ID):
    R=defaultdict(list)
    for l in ls:
        o=sorted([i for i in ids if OWN.get(i)!=l],key=lambda i:-L[i][l]); [R[i].append(1+a*(len(ids)-1)/(len(o)-1)) for a,i in enumerate(o)]
    return {i:round(float(np.mean(R[i])),1) for i in sorted(R,key=lambda i:np.mean(R[i]))}
L=lists(D); print("\nother people's lists, all four:",ranks(L,LS))
for l in LS: print(f"  without {l}'s list:",ranks(L,[x for x in LS if x!=l]))
print("  points on the lists, skribe / drift / big / shuffled words:",{l:[round(L[i][l]) for i in ("skribe","drift","big","shuffled")] for l in LS})
P=lists(tab(lambda a:float(a<2))); print("  marks = passed or not (2 error widths):",ranks(P,LS))
print("  three lists nobody of skribe or wheels wrote, mean points:",{i:round(np.mean([L[i][l] for l in LS if l!="Quadrada"]),1) for i in ("skribe","drift","big","stream","echo")},"| Markelov and Beyer only:",{i:round((L[i]["Markelov"]+L[i]["Beyer"])/2,1) for i in ("skribe","drift","big","stream","echo")})
