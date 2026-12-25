from hcap import *; import time
if __name__=="__main__":
    B=lang("castilian"); G=S([x for a,v in B.items() if a!=HID["castilian"][0] for x in v],220)
    T=S(halves(disguise(CH(),7)[0],500)[0],130); t=time.time(); island((T,G,1000,40,((40,60),(80,130),(130,220)))); print("one island",time.time()-t)
