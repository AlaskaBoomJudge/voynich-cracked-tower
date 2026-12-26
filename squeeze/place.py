from groups import *
A,_=load(); L=[];pp=defaultdict(list); sc=pages()
for o in A:
    if len(o["bx"])!=len(o["W"]): L.append(np.nan); continue
    k=np.cumsum([0]+[len(x[0]) for x in o["W"]]); e=[abs(o["st"][k[i]]-o["bx"][i])/U for i in range(len(o["W"]))]; f=np.mean(np.array(e)>1); L.append(f); pp[o["p"]].append(f)
L=np.array(L); print("lines without equal word count",np.isnan(L).sum(),"| share of words off: lines 0:",(L==0).mean(),"<.2",(L<.2).mean(),">.5",(L>.5).mean())
v=sorted((np.mean(x),p,len(x),round(sc[p]["score"],3),meta[p].get("H")) for p,x in pp.items()); print([(p,round(a,2),n,s,h) for a,p,n,s,h in v[-50:]]); print(sum(a<.15 for a,*_ in v),len(v))
