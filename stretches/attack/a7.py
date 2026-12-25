import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from a2 import *
def sh(s,i): r=random.Random(i); W=[w for _,x in s for w in x]; o=[]; [o.extend(r.sample(W[a:a+500],len(W[a:a+500]))) for a in range(0,len(W),500)]; return lines(o,250)
go([(f"{n}|{k}|shuffled in 500s",sh(cut(tup(k),SZ[n]),1),(k,),51,6) for k in("classic_livy","castilian_sevillana_medicina","latin_herbarium_egerton747") for n in SZ]+[(f"{n}|{k}|shuffled in lines of 10",lines([w for a in range(0,SZ[n],10) for w in random.Random(a).sample([w for _,x in cut(tup(k),SZ[n]) for w in x][a:a+10],len([w for _,x in cut(tup(k),SZ[n]) for w in x][a:a+10]))],250),(k,),51,6) for k in("classic_livy","castilian_sevillana_medicina") for n in SZ],"a7.jsonl")
