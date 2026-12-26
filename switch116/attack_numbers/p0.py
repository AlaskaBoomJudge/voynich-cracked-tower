from base import *
for r in("ZL","IT","RF"):
  for cm in(True,False):
    P=read(r,cm); L=P["f116r"]["L"]; st=P["f116r"]["st"]; X=tab(L,kt); Y=tab(L,ed)
    print(r,"comma=space" if cm else "comma joined","pages",len(P),"lines",len(L),"starts",[i+1 for i,s in enumerate(st) if s],"k,t",X[:30].sum(0),X[30:].sum(0),"edy,ey",Y[:30].sum(0),Y[30:].sum(0),"best cut kt",Gc(X).argmax()+5,round(Gc(X).max(),1),"at30",round(Gc(X)[25],1),"edy",Gc(Y).argmax()+5,round(Gc(Y).max(),1),"at30",round(Gc(Y)[25],1))
    a=[];b=[]
    for p,d in P.items():
        if len(d["L"])>=12: a.append((round(Gc(tab(d["L"],kt)).max(),1),p,int(Gc(tab(d["L"],kt)).argmax())+5)); b.append((round(Gc(tab(d["L"],ed)).max(),1),p))
    print("   ",[(float(x),p,c) for x,p,c in sorted(a)[::-1][:7]],len(a)); print("   ",[(float(x),p) for x,p in sorted(b)[::-1][:6]])
P=read(); d=P["f116r"]; X=tab(d["L"],kt); Y=tab(d["L"],ed); q=par(d["st"])
print("paragraph k,t edy,ey:",[(i+1,X[q==i].sum(0).astype(int).tolist(),Y[q==i].sum(0).astype(int).tolist()) for i in range(8)])
print("line k,t,edy,ey"); print([(i+1,*map(int,(*X[i],*Y[i]))) for i in range(50)])
no=lambda s:tab(d["L"],lambda w:(cn(w,s[0]),cn(w,s[1])))
for n,s in(("open k/t",("k","t")),("bench K/T",("K","T")),("p,f",("pP","fF"))): Z=no(s); print(n,Z[:30].sum(0),Z[30:].sum(0))
# bug check: words with several letters
w=[w for l in d["L"] for w in l]; print("words with 2+ of k t",[x for x in w if sum(kt(x))>1],"cthh etc",[x for x in w if re.search("[TKP]h",x)])
