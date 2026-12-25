from prof import *
byn=sorted(P4,key=lambda n:NR[n])
X={"Vienna 4135 project order":cat(P4),"Vienna 4135 page order":cat(byn),"Voynich ZL 2+3":VS["ZL","23"],"Voynich IT 2+3":VS["IT","23"],"Voynich ZL 1":VS["ZL","1"],"Voynich IT 1":VS["IT","1"],"Torrella":latin(HID["latin"][3],30000)}
for n,s in X.items():
    o=[]
    for L in(5000,10300,15000,21500):
        v=[tie(s[i:i+L]) for i in range(0,len(s)-L+1,500)]
        if v: o.append(f"{L}: {np.mean(v):5.1f} ({min(v):.0f} to {max(v):.0f}, {len(v)} windows)")
    print(f"{n:28s}"+" | ".join(o),flush=True)
