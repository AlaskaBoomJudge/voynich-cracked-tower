from jftexts import *
import pickle
D=dict(V={f"{e}{h}":L for (e,h),L in VO.items()},B={n:book(n,21700) for n in F},O={"self1":cutl(TX("selfcopy_1"),21700),"self2":cutl(TX("selfcopy_2"),21700),"naibbe":cutl(TX("naibbe"),21700)})
D["LA"]={f"{e}{k}":lseam(VO[e,"23"],9100+k) for e in("ZL","IT") for k in range(6)}
D["LA1"]={f"{e}{k}":lseam(VO[e,"1"],9200+k) for e in("ZL","IT") for k in range(4)}
D["st5"]={n:stock(D["B"][n],5,2,9300+i)[0] for i,n in enumerate(F)}
pickle.dump(D,open(W+"/d.pkl","wb")); print({k:{a:len(b) for a,b in v.items()} for k,v in D.items()}); print(V[:3])
