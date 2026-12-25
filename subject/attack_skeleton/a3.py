"""steady core: how many of 12 pairs do the section fakes themselves reach, each scored against the others? And text overlap of practice and test books"""
import sys;sys.path.insert(0,"subject/skeleton")
from core import *
T={k:tok(v[0]) for k,v in T12.items()};D=devbooks();g=lambda w:{tuple(w[i:i+6]) for i in range(len(w)-5)};GD={k:g(v[0]) for k,v in D.items()}
for k,w in T.items():
    G=g(w);b=max(GD,key=lambda x:len(G&GD[x]));print(k,len(w),"most shared 6-word runs with practice book",b,f"{len(G&GD[b])/len(G):.4f}",flush=True)
V=pickle.load(open("subject/skeleton/voy.pkl","rb"));r=np.random.default_rng(99);M=150;H=np.zeros(M);hv=0;ps=[]
FA={s:(behave(P,50,r,perm=False),[behave(seam(P,r,.4),50,r,perm=False) for _ in range(M)]) for s,P in V.items()}
for x,z in [(a,b) for p in PAIRS for a,b in(p,p[::-1])]:
    v=pair(None,V[z],r,FA[x][0])["aucf"];q=np.array([pair(None,V[z],r,d)["aucf"] for d in FA[x][1]]);t=np.nanpercentile(q,95);H+=q>t;hv+=v>t;ps.append((1+(q>=v).sum())/(M+1));print(x,z,round(v,2),round(t,2),"p",round(ps[-1],3))
print("Voynich hits",hv,"| fakes' hits: mean",H.mean(),"share with 3 or more",(H>=3).mean(),"2 or more",(H>=2).mean())
