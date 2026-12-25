from load import *
from keypow import prep,mats,test
print("last sign of word k x words from k+2 on: z word / sign / sign pair;  ('+4' = from k+4 on)")
for t,f in(("ZL",ZL),("IT",IT)):
    for h in("1","2","3","23"):
        L0,G0=prep(voy(f,h)); o=[]
        for k in range(4):
            for gap in(2,4):
                j=[i for i,l in enumerate(L0) if len(l)>k+gap+1]; L=[L0[i] for i in j]; X=[[l[k],"-"]+l[k+gap:] for l in L]; o.append(f"k{k+1}{'+4' if gap==4 else ''} {test(X,G0[j],lambda l:l[0][-1],200).round(1)}")
        print(t,h," ".join(o),flush=True)
