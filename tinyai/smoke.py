import sys;sys.path.insert(0,'tinyai')
from gpt import *
from collections import Counter
f=folds(); print(len(P),len(V),"".join(V[4:]).encode())
for i in range(8):
    c=Counter()
    for n,s,_ in P:
        if f[n]==i: c[str(meta[n].get('H'))+str(meta[n].get('L'))]+=len(s)
    print(i,dict(c))
torch.set_num_threads(5); X=lambda t:[seq(n,s,0) for n,s,_ in P if t(f[n])]
train(X(lambda i:i>1),X(lambda i:i==1),limit=150)
