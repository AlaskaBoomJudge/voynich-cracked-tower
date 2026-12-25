"""exact count for the borderline pass mark: same 200 seeds as practice2.py, scribe 1, pen habit"""
from practice2 import *
R=[x for x in read("ZL") if x["h"]=="1"];P=pairs(R);C=Chain(P,R,"1");W=weights(P,"1");A=[]
for k in range(200): z=Score(pairs(C.make(R,np.random.default_rng(k+1001),"pen",*W)),FN);A.append(max(z.calc("off")[3],z.calc("raw")[3]))
A=np.array(A);print("pen habit runs over 0.5:",(A>.5).sum(),"of 200; over 0.25:",(A>.25).sum())
