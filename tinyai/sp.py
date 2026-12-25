import sys;sys.path.insert(0,'tinyai')
from gpt import *
f=folds(); X=[seq(n,s,0) for n,s,_ in P if f[n]>1]; rng=np.random.default_rng(0)
for th in(3,6):
    torch.set_num_threads(th); m=GPT()
    for B,T in((24,256),(12,256)):
        x,y=batch(X,rng,B,T); t=time.time()
        for _ in range(4): F.cross_entropy(m(x).flatten(0,1),y.flatten(),ignore_index=-1).backward()
        print(th,B,T,(time.time()-t)/4)
    t=time.time(); loss(m,X[:10]); print("eval",sum(map(len,X[:10])),time.time()-t)
