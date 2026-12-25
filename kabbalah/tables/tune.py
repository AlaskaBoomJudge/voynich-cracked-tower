"""knobs of the fitted wheels, set on scribe 1 only"""
from facts import *
import time
V={k:facts(LAY[k][1],k,8) for k in "123"}; lo={f:min(V[k][f] for k in V) for f in FACT}; hi={f:max(V[k][f] for k in V) for f in FACT}
span={f:(lo[f]-.25*abs(lo[f]),hi[f]+.25*abs(hi[f])) for f in FACT}; span["strict order %"]=(lo["strict order %"]-5,100); R=[]
for step in(0,.05,.1,.2):
    for top in(6,10,15,25):
        for page in(0,20,50,150):
            F=facts(fitted("1",3,step=step,top=top,page=page,joinrule=True,start=True),"1",8); m=[f for f in FACT if not span[f][0]<=F[f]<=span[f][1]]
            d=sum(abs(F[f]-V["1"][f])/max(hi[f]-lo[f],.1*abs(hi[f])) for f in FACT); R.append((len(m),d,step,top,page,m)); print(R[-1],flush=True)
print("BEST",sorted(R,key=lambda x:x[:2])[:6])
