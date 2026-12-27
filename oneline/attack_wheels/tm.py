from wheels import *; import time
t=Txt("ZL"); f=freq(t,0); a=time.time(); Z,_=t.lines(t.Y,"page"); Wpow(t,Z,0,f); b=time.time(); A,W=sub(t,t.Y,0,f,(0,)); c=time.time(); R=coh(t,A,W,0,f,orders_ZL[1]); print(b-a,c-b,time.time()-c,len(f)); print(best(R[1],f))
