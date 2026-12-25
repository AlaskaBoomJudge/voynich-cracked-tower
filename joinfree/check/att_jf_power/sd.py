from core import *
R=[]; f=open("d.pkl","rb")
try:
    while 1: R.append(pickle.load(f))
except Exception: pass
D={(n,s):z for n,s,K,v,z in R}; VAR={(n,s):(K,v) for n,s,K,v,z in R}; import d; ss=[s for s in d.S0 if (("VOY","ZL"),s) in D]; N=list(dict.fromkeys(n for n,_ in D)); N.sort()
def g(k): return [n for n in N if n[0]==k]
print(len(R),"done"); print(f"{'setting':28s} Voy ZL IT grp k8 | look-alikes max, memory max | hidden || rep Voy | look max | memory | hidden")
for s in ss:
    f=lambda n,i:D.get((n,s),np.full(6,np.nan))[i]
    o=lambda i:f"{f(('VOY','ZL'),i):5.1f} {f(('VOY','IT'),i):5.1f} | {np.nanmax([f(n,i) for n in g('look')]):4.1f} {np.nanmax([f(n,i) for n in g('memory')]):4.1f} | "+" ".join(f"{f(n,i):5.1f}" for n in g("hidden stock5 habits"))
    print(f"{s:28s} {o(3)} || {o(0)} || K{VAR[('VOY','ZL'),s][0]} var {100*VAR[('VOY','ZL'),s][1]:.0f}% k2/4/16/32 ZL {' '.join(f'{f((chr(86)+chr(79)+chr(89),chr(90)+chr(76)),i):.1f}' for i in(1,2,4,5))} IT {' '.join(f'{f((chr(86)+chr(79)+chr(89),chr(73)+chr(84)),i):.1f}' for i in(1,2,4,5))}")
near=[s for s in ss if "apart" not in s]; far=[s for s in ss if "apart" in s]
for nm,Q in(("neighbour settings",near),("words further apart",far)):
    for i0,lab in(((1,2,3,4,5),"groups, any directions"),((3,),"groups, 8 directions"),((0,),"repeat")):
        m={n:max((np.nanmax([D[n,s][i] for i in i0]),s) for s in Q if (n,s) in D) for n in N}; print(nm,lab,"| best over",len(Q),"settings:"," ; ".join(f"{n[0][:6]} {n[1][:4]} {a:.1f} ({s})" for n,(a,s) in m.items()))
