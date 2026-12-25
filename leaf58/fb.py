# front against back, paragraph by paragraph; swap-gain test for leaf vs fakes; f107v run
from base import *
for f in("ZL","IT"):
    b=Bk(f); S=[]
    for n in LEAF:
        for q,top,end in b.L[n]:
            if top: S.append((n,[]))
            S[-1][1].extend(w for w in q if "?" not in w)
    T={"al":lambda w:"al" in w,"ar":lambda w:"ar" in w,"ol":lambda w:"ol" in w,"q start":lambda w:w[0]=="q","ain/aiin":lambda w:"ai" in w,"ends y":lambda w:w[-1]=="y","C or S start":lambda w:w[0] in "CS","ed":lambda w:"ed" in w,"2+ units":lambda w:len(re.findall("[ao][lr]",w))>1}
    print(f,[(n,len(w)) for n,w in S])
    for k,h in T.items(): print("  %-13s"%k,[round(100*np.mean([h(w) for w in ws])) for _,ws in S]," front %.1f back %.1f"%tuple(100*np.mean([h(w) for w in ws]) for ws in(b.r,b.v)))
    # change of each rate between the sides of other long leaves
    for k in("q start","ain/aiin","ol"):
        d=[(abs(100*np.mean([T[k](w) for w in b.pg[n]])-100*np.mean([T[k](w) for w in b.pg[n[:-1]+"v"]])),n) for n in b.pg if n[-1]=="r" and n not in LEAF and n[:-1]+"v" in b.pg and min(len(b.pg[n]),len(b.pg[n[:-1]+"v"]))>250]; x=abs(100*np.mean([T[k](w) for w in b.r])-100*np.mean([T[k](w) for w in b.v])); print("   side change",k,round(x,1),"other long leaves as large:",sum(v>=x for v,_ in d),"of",len(d))
b=Bk("ZL"); print([" ".join(q) for q,_,_ in b.L["f107v"][12:23]])
