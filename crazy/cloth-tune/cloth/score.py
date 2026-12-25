import sys;from cloth import *
for h in("1","2","3","23"):
    for f in("ZL","IT"):
        P=load.voy(f,h);o=run(P,400,1,True)
        if o["p"]<=.02: print("  first 400:",f,h,o["p"]);o=run(P,2000,2,True)
        print(f"{f} scribe {h}: z {o['z']:.2f} p {o['p']:.4f} at {o['where']}, sheets positive {o['sheets']:.2f}\n   next best {o['top']}\n   slants {o['slants']}",flush=True)
