"""Look at the outside tests on the FITTING sheets of the home group and on whole other groups' first halves only. No program text is scored here."""
from base import *; from outside import *; import time
h=sheets("home"); tr=h[0::2]
t=time.time(); outside(tr,reference(h[1::2])); print("one text",round(time.time()-t,2),"s")
f,e=jack(tr,reference(h[1::2]))
for n in NAMES: print(f"{n[1]:46s} {f[n[0]]:7.2f} +- {e[n[0]]:.2f}")
