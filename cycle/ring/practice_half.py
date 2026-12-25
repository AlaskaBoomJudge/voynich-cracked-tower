from practice import *
from half import Half
def run2(t):
    if "23Bh" not in C: C["23Bh"]=Half("ZL")
    return run(t)
if __name__=="__main__":
    done={json.loads(l)["t"] for l in open("practice_half.jsonl",encoding="utf8")}; T=[t for i,t in enumerate(tasks("23Bh")) if t[1]=="no" and i%2==0 or t[1]=="yes" and t[3]["share"]>.3 and t[4]%2==0]; T=[t for t in T if repr(t) not in done]; print(len(done),len(T))
    with Pool(3) as p,open("practice_half.jsonl","a",encoding="utf8") as f:
        for t,o in zip(T,p.imap(run2,T)): f.write(json.dumps(dict(t=repr(t),**o))+"\n"); f.flush()
