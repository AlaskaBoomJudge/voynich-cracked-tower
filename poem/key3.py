from key2 import *
for t,f in(("ZL","zl/ZL3b-n.txt"),("IT","../../replication/IT2a-n.txt")):
    for h in("1","23","2","3"): a,b=key2(voy(f,h),1000); print(f"Voynich {t} scribe {h}: own line {a:.1f}, next line {b:.1f}",flush=True)
