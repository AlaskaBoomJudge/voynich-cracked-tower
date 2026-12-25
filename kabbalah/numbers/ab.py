from gem import *
V=voy(); f={h:signs([w for _,L in V[h] for l in L for w in l]) for h in V}; print("sign difference (bits x1000): scribes 1v2 %.0f 1v3 %.0f 2v3 %.0f"%tuple(1000*js(f[a],f[b]) for a,b in("12","13","23")))
la=book("latin_herbarium_egerton747")[2000:12500]; lb=book("latin_michael_scot_liber_introductorius")[2000:12500]; h=hebrew()[:10500]; h2=hebrew(False)[:10500]; D,vn=notation([w for _,L in V["3"] for l in L for w in l])
for n,a,b,T in(("Hebrew gospel v Genesis",h,h2,VAL),("Latin herbal v astrology",la,lb,LT)):
    for k,g in(("Hebrew no.",heb),("Roman no.",roman),("Voy. notation",vn)): print(n,k,"%.0f"%(1000*js(*(signs([g(sum(T.get(c,3) for c in w)) for w in x]) for x in(a,b)))))
