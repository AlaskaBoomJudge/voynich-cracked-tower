"""Afterthought, chosen after the run: how often do the plants land where scribe 1 landed (off .44, raw .46)? same seeds as practice2.py"""
from practice2 import *
R=[x for x in read("ZL") if x["h"]=="1"];P=pairs(R);C=Chain(P,R,"1");W=weights(P,"1")
T={"straight on, real words":lambda r:sham(R,r,P,"1"),"straight on, handy stops":lambda r:sham(R,r,P,"1",True),"carries on, repainted":lambda r:C.make(R,r,"paint",*W),"half forgets":lambda r:C.make(R,r,"half",*W),"pen habit":lambda r:C.make(R,r,"pen",*W)}
for n,f in T.items():
    A=np.array([(lambda z:(z.calc("off")[3],z.calc("raw")[3]))(Score(pairs(f(np.random.default_rng(k+1001))),FN)) for k in range(200)])
    print(f"{n:26s} of 200: main <= .46: {(A.max(1)<=.46).sum()}, main >= .46: {(A.max(1)>=.46).sum()}, raw <= .46: {(A[:,1]<=.46).sum()}, raw >= .46: {(A[:,1]>=.46).sum()}, off <= .44: {(A[:,0]<=.44).sum()}",flush=True)
