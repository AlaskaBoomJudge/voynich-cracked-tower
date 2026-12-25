from em import *
B=voyb("ZL"); rng=np.random.default_rng(91); O=shuffles(B,1000,rng); cp=comps(B)
for m in (1,.7):
    p=sorted(round(etest(synth(B,rng,letters=msg(B,rng),mult=m,comp=cp),rng,O)[0],3) for _ in range(40)); print("strength",m,"share with p>=.5:",np.mean(np.array(p)>=.5),"<=.02:",np.mean(np.array(p)<=.02),"<=.002:",np.mean(np.array(p)<=.002),[float(x) for x in p],flush=True)
