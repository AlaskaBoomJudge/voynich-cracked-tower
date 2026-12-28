"""The builder's own kept planted texts, scored again with the next word left out (2 and 3 on only)"""
from lib import *; import json
def job(n): L=mx.make(tuple(n),"kept"); return dict(n=n,a=theirs(L,(1,2,3),1,60),b=theirs(L,(2,3),1,60))
if __name__=="__main__":
    from multiprocessing import Pool
    J=[("case",f,h,s,x,i) for i in range(40,44) for f in("writers","shuffled") for h in("own","voy") for s in(.1,.25,.5) for x in("runs","lines")]+[("case","none",h,1,"all",i) for h in("own","voy") for i in range(40,52)]
    with Pool(4) as P, open("mixlatin/attack/q2c.jsonl","w") as g:
        for o in P.imap_unordered(job,J): g.write(json.dumps(o)+"\n"); g.flush()
