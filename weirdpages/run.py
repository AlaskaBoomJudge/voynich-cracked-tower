import json; from core import *
def go(f):
    P,dull=load(f); B=Book(P); R={}
    odd={i:np.where(B.pg==i)[0][::2] for i in range(len(P))}; ev={i:np.where(B.pg==i)[0][1::2] for i in range(len(P))}
    top={i:np.array_split(np.where(B.pg==i)[0],2)[0] for i in range(len(P))}; bot={i:np.array_split(np.where(B.pg==i)[0],2)[1] for i in range(len(P))}
    for m in("whole","peers"):
        M,sg,par=final(B.score(m)); R[m]=dict(M=M,sg=sg)
        for h,s in(("odd",odd),("even",ev),("top",top),("bot",bot)): R[m][h]=final(B.score(m,80,1,s))[0]
        print(f,m,{k:np.round(v,4).tolist() for k,v in par.items()},flush=True)
    return P,dull,B,R
if __name__=="__main__":
    import pickle
    O={f:go(f) for f in FILES}
    pickle.dump({f:dict(names=o[2].names,R=o[3],dull=o[1]) for f,o in O.items()},open("weirdpages/scores.pkl","wb"))
    P,dull,B,R=O["ZL"]; I=O["IT"]; N=len(P); size=np.array([sum(len(l[0]) for l in x) for _,x in P]); ix={n:i for i,n in enumerate(I[2].names)}
    S={m:tot(R[m]["M"]) for m in R}; fin=(S["whole"]+S["peers"])/2; both=np.array([i for i,n in enumerate(B.names) if n in ix]); IF=(tot(I[3]["whole"]["M"])+tot(I[3]["peers"]["M"]))/2
    print("length v score",{m:spear(S[m],size).round(2) for m in S},"whole v peers",spear(S["whole"],S["peers"]).round(2))
    print("ZL v IT",spear(fin[both],[IF[ix[B.names[i]]] for i in both]).round(2),"missing in IT",[n for n in B.names if n not in ix])
    H={h:(tot(R["whole"][h])+tot(R["peers"][h]))/2 for h in("odd","even","top","bot")}; big=size>=100
    print("halves odd/even",spear(H["odd"],H["even"]).round(2),"100+ words",spear(H["odd"][big],H["even"][big]).round(2),"top/bottom",spear(H["top"],H["bot"]).round(2))
    for m in R: 
        print(m,"halves per measure",{f:spear(R[m]["odd"][:,j],R[m]["even"][:,j]).round(2) for j,f in enumerate(FN)}); C=np.array([[spear(R[m]["M"][:,a],R[m]["M"][:,b]) for b in range(7)] for a in range(7)]); print("  measures with each other\n",C.round(2))
    rk=lambda x:np.argsort(np.argsort(-x))+1
    r=rk(fin); ri=rk(IF); drop=[]
    for j in range(7): k=[x for x in range(7) if x!=j]; drop.append(rk(((R["whole"]["M"]+R["peers"]["M"])[:,k]@WT[k])/WT[k].sum()))
    drop=np.array(drop).max(0); hr={h:rk(H[h]) for h in H}; T=[]
    for i in np.argsort(-fin):
        n=B.names[i]; d=dull[n]; bad=d["bad"]/d["words"]; why=[]
        if min(H["odd"][i],H["even"][i])<=0 and (H["odd"][i]<=np.median(H["odd"]) or H["even"][i]<=np.median(H["even"])): why.append("half")
        if n not in ix or ri[ix[n]]>30: why.append("IT")
        if drop[i]>30: why.append("one-measure")
        if bad>.05: why.append("unreadable")
        T.append(dict(page=n,rank=int(r[i]),group=B.G[i],words=int(size[i]),score=round(fin[i],2),whole=round(S["whole"][i],2),rw=int(rk(S["whole"])[i]),peers=round(S["peers"][i],2),rp=int(rk(S["peers"])[i]),odd=int(hr["odd"][i]),even=int(hr["even"][i]),top=int(hr["top"][i]),bot=int(hr["bot"][i]),it=int(ri[ix[n]]) if n in ix else None,worst=int(drop[i]),bad=round(bad,3),fails=why,mw=R["whole"]["M"][i].round(1).tolist(),mp=R["peers"]["M"][i].round(1).tolist(),sg={k:round(float(R["peers"]["sg"][k][i]),1) for k in SCAL}))
    json.dump(T,open("weirdpages/pages.json","w"),indent=0)
    print("measures:",FN)
    for t in T[:45]: print(*[t[k] for k in("rank","page","group","words","score","whole","rw","peers","rp","odd","even","top","bot","it","worst","bad","fails","mw","mp","sg")])
    print("top WHOLE",[B.names[i] for i in np.argsort(-S["whole"])[:20]]); print("top PEERS",[B.names[i] for i in np.argsort(-S["peers"])[:20]])
    print("SURVIVORS",[t["page"] for t in T if not t["fails"]][:14])
