import sys;sys.path.insert(0,"subject/skeleton")
from base import *
# list the common words NOT labelled grammar, for hand checking (no scoring)
A={k:(tok(v[0]),v[1]) for k,v in T12.items()}; A.update(devbooks())
for k,(w,l) in A.items():
    c=Counter(w).most_common(100); print(k,len(w),l,"| content:"," ".join(x for x,_ in c if x not in FW[l]),"| F",sum(x in FW[l] for x,_ in c[:50]),sum(x in FW[l] for x,_ in c))
