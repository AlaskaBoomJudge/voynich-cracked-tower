import sys;sys.path.insert(0,'tinyai')
from gpt import *
import importlib.util
src=open('tinyai/chain.py',encoding='utf8').read().split("res={}")[0]; exec(src)
for a in(0,3):
    v=a+1; r=[]
    for o in(1,2,3,4,5,6):
        C=fit([s for m_,s,_ in P if f[m_] not in(a,v)],o); b=[x for m_,s,_ in P if f[m_]==v for x in bits(C,s,o)]; r.append(round(sum(b)/len(b),3))
    print(os.environ.get("TXT","zl"),"run",a,"val group",v,"chains 1..6",r,flush=True)
