from match2 import *
def grams(S,n=8):
    return {tuple(x[i:i+n]) for _,x in S for i in range(len(x)-n+1)}
if __name__=="__main__":
    t=target(38000); print("sections",[a for a,_ in t][:3],"...",[a for a,_ in t][-2:],"words",sum(len(x) for _,x in t)); a=grams(t)
    for g in("pliny","others"):
        s=guideset(g); b=grams(s); print(g,"8-word runs of the target also in the guide:",len(a&b),"of",len(a), [k for k,_ in s][:2],[k for k,_ in s][-2:]); print([" ".join(z) for z in list(a&b)[:5]])
