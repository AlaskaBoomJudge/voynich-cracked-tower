import sys,time,json
from fakes import *
h=sys.argv[1]; g0=float(sys.argv[2]); K=int(sys.argv[3])
D=load("ZL",h); M=Maker(D); res={}
for gam in map(float,sys.argv[4].split(",")):
    for kind in("alter","choose","mix"):
        rng=np.random.default_rng(100); lf=M.tune(kind,gam,rng); r={1:[],2:[]}; nl=[]
        for k in range(K):
            o,_=M.make(kind,lf,gam,rng); d=M.asD(o)
            if k<5: nl.append(M.neigh(o))
            for rule in(1,):
                if kind=="alter3" and rule==1: continue
                s=score(build(d,rule),rule); r[rule].append([s[x] for x in("L","near","far","bw","body","body|q","n","sdf")])
        for rule in(1,):
            if r[rule]:
                a=np.array(r[rule]); p=np.percentile(a[:,0],[5,50,95]); print(f"s{h} like {gam:.2f} ({np.mean(nl):+.4f}) {kind:7s} reading {rule}: L {p[1]:+.2f} [{p[0]:+.2f},{p[2]:+.2f}] over .5: {(a[:,0]>.5).mean():.2f} | near {np.median(a[:,1]):+.2f} sd {a[:,1].std():.2f} far {np.median(a[:,2]):+.2f} | q effect {np.median(a[:,3]):.2f} | body z {np.median(a[:,4]):.1f} body|q z {np.median(a[:,5]):.1f} [{np.percentile(a[:,5],5):.1f},{np.percentile(a[:,5],95):.1f}] | n {a[0,6]:.0f} spread {a[:,7].mean():.2f}",flush=True)
