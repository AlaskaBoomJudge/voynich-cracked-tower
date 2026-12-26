import json,os,numpy as np
D=os.path.dirname(os.path.abspath(__file__)); R=json.load(open(D+"/voynich.json"))
TW=[set(x) for x in("CS","kt","pf","TK","PF","mg","lr")]
for t,s in(("ZL","all"),("IT","all"),("ZL","scribe1"),("ZL","scribe2"),("ZL","scribe3")):
    q=sorted([r for r in R if r["kind"]=="back" and r["text"]==t and r["sub"]==s and set(r["pair"].replace("/","")) not in TW and r["open"]>=.15 and r["S"] is not None],key=lambda r:r["S"])
    v=np.array([r["S"] for r in q]); print("\n",t,s,len(q),"pairs with open>=.15; S 5/25/50/75/95",np.percentile(v,[5,25,50,75,95]).round(1),"share<=1:",(v<=1).mean().round(2),"<=5",(v<=5).mean().round(2),">=50",(v>=50).mean().round(2))
    print("   "," ".join(f"{r['pair']}:{r['S']:.1f}({r['open']:.2f},R{r['R']:.2f})" for r in q))
q=[r for r in R if r["kind"]=="cut"]
for w in {tuple(r["want"]) for r in q}: 
    v=sorted([(r["S"],r["pair"]) for r in q if tuple(r["want"])==w and r["open"]>=.15 and set(r["pair"].replace("/","")) not in TW]); print("cut to",w,len(v),np.percentile([a for a,_ in v],[5,50,95]).round(1),[(b,round(a,1)) for a,b in v[:12]])
q=[r for r in R if r["kind"]=="planted"]
for k in sorted({r["pair"][2:] for r in q}): v=[r["S"] for r in q if r["pair"][2:]==k and sum(r["want"])>1000]; print("planted in Voynich",k,len(v),np.round([np.mean(v),max(v)],1))
