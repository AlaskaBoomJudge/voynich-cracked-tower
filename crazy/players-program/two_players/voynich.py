from run import *
LOG=os.path.join(os.path.dirname(os.path.abspath(__file__)),"voynich.txt")
for f,n in(("data/raw/zl/ZL3b-n.txt","ZL"),("replication/IT2a-n.txt","IT")):
    for h in("23","1","2","3"): test(f"Voynich {n} scribe {h}",voy(f,h),K=999,log=LOG)
