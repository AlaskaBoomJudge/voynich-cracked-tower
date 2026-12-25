from fill import *
import json
def job(a):
    r,h,b=a; t=voy({"ZL":"data/raw/zl/ZL3b-n.txt","IT":"replication/IT2a-n.txt"}[r],h); rng=np.random.default_rng(100*int(h)+b+(r=="IT")*1000)
    if b: t=seambook(t,rng)
    base,tab=table(t,True,rng); R=rules(t,True); p={}
    for k,(g,v) in tab.items(): p[k]=(v-base if k.startswith("word ") or "commonest" in k else min(g,v-base))/base
    gr=greedy(t,True,rng); B={f"{i}{j}":bridge(t,rng,i,j) for i in(0,1,2) for j in(0,1,2)} if not b else {}
    return dict(r=r,h=h,b=b,n=len(t.w),base=base,p=p,raw={k:v for k,(g,v) in tab.items()},merge=[k for k in R if R[k][0]=="merge"],greedy=[float(x) for x in gr[:5]]+[gr[5]],bridge=B)
if __name__=="__main__":
    J=[(r,h,b) for b in range(11) for r in("ZL","IT") for h in"123"]
    with Pool(8) as p: O=p.map(job,J,chunksize=1)
    json.dump(O,open(os.path.join(H,"voynich.json"),"w"))
    G={(o["r"],o["h"],o["b"]):o for o in O}; C=[(r,h) for r in("ZL","IT") for h in"123"]
    print("words, own order:",{r+h:(G[r,h,0]["n"],round(G[r,h,0]["base"],3)) for r,h in C}); print("made-up books' order:",{r+h:round(float(np.mean([G[r,h,b]["base"] for b in range(1,11)])),3) for r,h in C})
    names=sorted({k for c in C for k in G[c+(0,)]["p"]},key=lambda k:-np.mean([G[c+(0,)]["p"].get(k,-1) for c in C]))
    print("\nrise as share of own order (needs +0.50 in all six); in brackets highest of 10 made-up books")
    for k in names[:22]+[k for k in names if k in O[0]["merge"] or k.startswith(("every","line","1 in","2 in","like","same"))]: print(f"{k:28s}"+"  ".join(f"{G[c+(0,)]['p'].get(k,float('nan')):+.2f} ({max(G[c+(b,)]['p'].get(k,-9) for b in range(1,11)):+.2f})" for c in C)+"   all six" *all(G[c+(0,)]["p"].get(k,-1)>=.5 for c in C))
    print("\nbest combination, unseen half: before -> after (chance)")
    for c in C: g=G[c+(0,)]["greedy"]; print(c,f"{g[2]:.3f} -> {g[3]:.3f} ({g[4]:.3f})",g[5],"| made-up after:",sorted(round(G[c+(b,)]["greedy"][3],3) for b in range(1,11)))
    print("\nbridge over the line end, by first/last words skipped, +- one standard error")
    for c in C: print(c," ".join(f"{k}:{v[0]:+.2f}+-{v[1]:.2f}" for k,v in G[c+(0,)]["bridge"].items()),"pairs",G[c+(0,)]["bridge"]["00"][2])
