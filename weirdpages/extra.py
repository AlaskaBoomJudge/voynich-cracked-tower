import json,pickle,glob,os,core; from core import *
P,dull=load("ZL"); T=json.load(open("weirdpages/pages.json")); s={t["page"]:t for t in T}; B=Book(P); N=len(P); nm=B.names; ix={n:i for i,n in enumerate(nm)}
ten=[t["page"] for t in T if not t["fails"]][:10]; print("ten",ten)
C=json.load(open("weirdpages/compare1.json")); v=np.array(C["VOYNICH"]["vscale"]); D=np.array([C[k]["vscale"] for k in C if k.startswith("drift")])
print("own drift copies: share of all pages above all 12 own copies",(v>D.max(0)).mean().round(2)); print({n:(round(v[ix[n]],2),round(D[:,ix[n]].max(),2)) for n in ten+["f58v"]})
# fairer peers
par={m:final(B.score(m))[2] for m in("peers",)}["peers"]; old=core.GMEM
order={n:i for i,n in enumerate(nm)}; late=np.array([B.G[i]=="1P" or(B.G[i]=="1H" and i>=ix["f87r"]) for i in range(N)]); A=B.style==0; bath=np.array([g=="2B" for g in B.G])
def alt(mask,names,lab):
    core.GMEM=lambda g,G:mask.copy() if g=="ALT" else old(g,G); keep=list(B.G)
    B2=Book(P); 
    for n in names: B2.G[ix[n]]="ALT"
    M,sg,_=final(B2.score("peers"),par); S=tot(M); base=np.array([tot(M)[i] for i in range(N)]); core.GMEM=old
    for n in names: i=ix[n]; print(" ",lab,n,"score",round(S[i],2),"rank if placed among all pages",1+(base>S[i]).sum(),M[i].round(1),{k:round(float(sg[k][i]),1) for k in SCAL})
alt(bath,["f76r"],"against bathing pages"); alt(A,["f58r","f58v"],"against style A"); alt(late,[n for i,n in enumerate(nm) if late[i] and B.G[i]=="1H"],"against late scribe 1")
alt(bath,["f76r"]+[n for i,n in enumerate(nm) if bath[i]],"bathing, all")
# traits
rng=np.random.default_rng(1); I=np.array([ix[n] for n in ten]); size=np.array([sum(len(l[0]) for l in x) for _,x in P]); fin=np.array([s[n]["score"] for n in nm]); npar=np.array([sum(l[1] for l in x) for _,x in P])
q=[meta[n]["Q"] for n in nm]; allp=list(meta); aq=[meta[n]["Q"] for n in allp]; edge=np.array([(lambda j:j in(0,len(allp)-1) or aq[j-1]!=aq[j] or aq[j+1]!=aq[j])(allp.index(n)) for n in nm]); nb=np.array([np.mean([fin[j] for j in(i-1,i+1) if 0<=j<N]) for i in range(N)])
sheet=[meta[n]["Q"]+meta[n].get("B","") for n in nm]; r=np.array(["r" in n for n in nm]); mostc=lambda x:lambda z:max(Counter(x[i] for i in z).values())
tr={"same scribe (largest count)":mostc([meta[n].get("H") for n in nm]),"same style":mostc([meta[n].get("L") for n in nm]),"same picture kind":mostc([meta[n]["I"] for n in nm]),"same quire":mostc(q),"same sheet":mostc(sheet),"recto pages":lambda z:r[z].sum(),"first or last page of a quire":lambda z:edge[z].sum(),"median length":lambda z:np.median(size[z]),"mean place in book":lambda z:np.mean(z),"neighbours' score":lambda z:nb[z].mean(),"mean number of paragraphs":lambda z:npar[z].mean()}
Z=[rng.choice(N,10,replace=False) for _ in range(10000)]
for k,f in tr.items(): a=f(I); d=np.array([f(z) for z in Z]); print(f"  {k}: {float(a):.2f}, random tens {d.mean():.2f}, p {min(1,2*min((d>=a).mean(),(d<=a).mean())):.3f}")
for lab,g in(("text-only pages (kind T or S)",np.array([meta[n]["I"] in"TS" for n in nm])),("late scribe 1 plant pages",late&np.array([g=="1H" for g in B.G])),("one-paragraph pages",npar<=1)): d=np.array([g[z].sum() for z in Z]); print("  after looking:",lab,g[I].sum(),"random",d.mean().round(2),"p",min(1,2*(d>=g[I].sum()).mean()).round(3))
# ring and label text
O,_=load("ZL",True); U=[u for u in O]; X=Book(U); lab=[]
o=X.score("whole",100); M,sg,_=final(o); t=M[:,TI]@np.array([2,2,1,1,1])/7; print("\nring and label text, pages",len(U)); [print(" ",X.names[i],int(X.nw[X.pg==i].sum()),round(t[i],2),M[i].round(1)) for i in np.argsort(-t)[:8]]
