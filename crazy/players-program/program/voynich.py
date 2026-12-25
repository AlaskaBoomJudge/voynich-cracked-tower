from run import *
LOG=os.path.join(os.path.dirname(os.path.abspath(__file__)),"voynich.txt")
done=open(LOG,encoding="utf8").read() if os.path.exists(LOG) else ""
for f,n in(("data/raw/zl/ZL3b-n.txt","ZL"),("replication/IT2a-n.txt","IT")):
    for h in("23","1","2","3"):
        if f"Voynich {n} scribe {h} " not in done: test(f"Voynich {n} scribe {h}",voy(f,h),K=599,log=LOG,top=6)
