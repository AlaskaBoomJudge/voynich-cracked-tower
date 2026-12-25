from vload import *
from collections import Counter,defaultdict
D=defaultdict(list)
for n,L in PG:
    m=meta.get(n,{}); k=sum(len(q[1:-1]) for q,t in L if not t)
    if k: D[m.get("H"),m.get("L"),m.get("I")].append(f"{n}:{m.get('Q')}{m.get('B')}:{k}")
for k,v in sorted(D.items(),key=str): print(k,len(v),*(v if k[0] in "2" or k[2]=="P" else v[:0]))
print({n for n,_ in PG if n not in meta})
