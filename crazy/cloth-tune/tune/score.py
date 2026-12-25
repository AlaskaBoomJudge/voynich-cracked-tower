import sys;from tune import *
for h in("1","2","3","23"):
    for f in("ZL","IT"):
        P=load.voy(f,h);o=run(P,200,1,True)
        if o["p"]<=.02: print("  first 200:",f,h,o["p"],o["where"],flush=True);o=run(P,1000,2,True)
        print(f"{f} scribe {h}: z {o['z']:.2f} p {o['p']:.4f} at {o['where']}, seen {o['seen']}, {o['ratio']:.3f} x chance, sheets positive {o['sheets']:.2f}\n   (score, seen, x chance on page, x chance nearby, z page, z nearby) {o['all']}",flush=True)
