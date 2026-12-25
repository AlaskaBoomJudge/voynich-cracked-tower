from d_ciphers import *
from e_swap import swap
import time
def z(T,kd,pg): t=1000*carry(T,kd); q=1000*np.array([carry(swap(T,pg),kd) for _ in range(12)]); return (t-q.mean(0))
J=[("Voynich",Q)]
for i,l in enumerate(("latin","italian")):
    u=bd.units(l,"L",N); J+=[("fixed table "+l,fixed(u,20+i)),("page table "+l,pagetable(u,20+i))]
w=rd(ROOT+"/recut/texts/latin_clean.txt"); J+=[("Latin itself",pour2(Q,w))]
for n,T in J:
    print(f"{n:22s}"," ".join(f"{kd} total own/other {1000*carry(T,kd)[0]:.1f}/{1000*carry(T,kd)[1]:.1f}, beyond joins {z(T,kd,False).round(1)};" for kd in("next","prev")),flush=True)
