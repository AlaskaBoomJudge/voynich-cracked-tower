from practice import *
from half import Half
def run2(t):
    if "23Bh" not in C: C["23Bh"]=Half("ZL")
    return run(t)
if __name__=="__main__":
    T=[t for i,t in enumerate(tasks("23Bh")) if t[1]=="no" and i%2==0 or t[1]=="yes" and t[3]["share"]>.3 and t[4]%2==0]; print(len(T))
    with Pool(3) as p,open("practice_half.jsonl","w",encoding="utf8") as f:
        for t,o in zip(T,p.imap(run2,T)): f.write(json.dumps(dict(t=repr(t),**o))+"\n"); f.flush()
