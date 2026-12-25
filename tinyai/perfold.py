import sys,io;sys.path.insert(0,'tinyai')
_p=print
import builtins
from chain import fit,bits,P,f,np
for k in range(8):
    r=[]
    for o in(2,3):
        # chain trained without k and k-1: exactly what the AI validated on k was trained on
        C=fit([s for m,s,_ in P if f[m] not in(k,(k-1)%8)],o); b=[x for m,s,_ in P if f[m]==k for x in bits(C,s,o)]; r.append(round(sum(b)/len(b),3))
    print("group",k,"chain2",r[0],"chain3",r[1],flush=True)
