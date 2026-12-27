"""Written after seeing run.txt: why does test 2 miss short planted waves? Is the wave finder broken, or is the order too loose?"""
import sys; sys.path.insert(0,"oneline/drifts"); from run import *
rk=lambda p:np.argsort(np.argsort(p)); full=place(REAL[0]+REAL[1]); g=np.random.default_rng(77)
for h in (0,1): d=abs(rk(place(REAL[h]))-rk(full)); print(f"half {h+1} against whole-sheet order: places moved, mean {d.mean():.1f}, most {d.max()}")
d=abs(rk(place(REAL[0]))-rk(place(REAL[1]))); print(f"half 1 against half 2: mean {d.mean():.1f}, most {d.max()}, two or more places {np.mean(d>=2):.0%}")
o=np.argsort(full); B=Book(*REAL); z=np.array([top(waves((B.draw(g)[1])[o][:,n2:]))[:2] for _ in range(1000)]); q=np.quantile(z,.95,0)
z=np.array([[top(waves(x[o][:,n2:]))[:2] for x in B.draw(g)] for _ in range(400)]); print("marks",q.round(3),"no wave, true order handed over, both halves:",np.mean((z>q).all(1),0))
print("planted wheel, TRUE order handed to the test (no real test can have this). Found in both halves: single sign, all signs; right period (within 10%) in both halves, by all signs")
for p in (4,7,12,20):
    for s in (.05,.1,.25,.5):
        r=[];mv=[]
        for _ in range(40):
            W=Z(plant(s,p,"sheets","signs",0,g)); t=[top(waves(x[o][:,n2:])) for x in W]; r.append([all(a[0]>q[0] for a in t),all(a[1]>q[1] for a in t),all(abs(np.log(a[4]/p))<np.log(1.1) for a in t)]); mv.append(abs(rk(place(W[0]))-rk(full)).mean())
        print(f"  period {p} sheets, {s:.0%}: {np.mean(r,0).round(2)}   sheets the half-line order moves after planting: {np.mean(mv):.1f} places")
print("full test 2 at 50% of words (order rebuilt from the other half): single | same sign+period | all | same period | one half single, all")
for p in (4,7,12,20): print(" ",p,np.mean([verdict2(*Z(plant(.5,p,"sheets","signs",0,g)),150,g) for _ in range(40)],0).round(2))
