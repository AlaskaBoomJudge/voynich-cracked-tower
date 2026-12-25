from core import *
for f in("ZL","IT"):
    L=load(f,keep=lambda t,p:t[0]!="P" or p in OUT); 
    for x in L: x["top"]=False
    s=Txt(L); s.lucky(100,20); E=s.E(s.score()); print("==",f,"other text, lines of 5 or more",len(L),"at E<=1 by kind",(E<=1).sum(0))
    for i in np.argsort(E.min(1))[:14]: k=E[i].argmin(); print(L[i]["id"],L[i]["raw"][:12],KINDS[k],"%.2g"%E[i,k],s.units[s.uarg[i]]," ".join(L[i]["words"])[:160])
