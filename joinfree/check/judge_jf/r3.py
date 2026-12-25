from mp import *; from multiprocessing import Pool
BO=D["B"]; mp_=lambda L,f:[[f(w) for w in x] for x in L]
DR={"as is":lambda w:w,"q off":lambda w:w[1:] if w[0]=="q" and len(w)>1 else w,"first off":lambda w:w[1:] if len(w)>1 else w,"last off":lambda w:w[:-1] if len(w)>1 else w,"a=o":lambda w:w.replace("a","o")}
def cyc(r_,L,p,seed):
    return L
def job(a):
    n,x,sd,kw=a; L=VOY[n] if n in VOY else D["LA"][n[2:]] if n[:2]=="LA" else D["LA1"][n[2:]] if n[:2]=="L1" else dress(BO[n[2:]],int(n[0]),71)
    if n[1:2]=="s": L=dress(BO[n[2:]],int(n[0]),71)[:1500]
    if kw.get("sh"): kw={}; L=L
    return a,score(mp_(L,DR[x]),seed=sd)[0]
if __name__=="__main__":
    J=[(n,x,s,{}) for x in DR for n in("ZL23","IT23") for s in(1,2,3)]+[("LA"+k,x,1,{}) for x in DR if x!="as is" for k in("ZL2","ZL3","ZL4","IT2","IT3","IT4")]
    J+=[(n,"as is",s,{}) for n in("ZL1","IT1") for s in(1,2,3)]+[("L1"+k,"as is",1,{}) for k in("ZL0","ZL1","ZL2","IT0","IT1")]
    G=collections.defaultdict(list)
    with Pool(5) as p:
        for a,z in p.imap(job,J): G[a[1],a[0] if a[0] in VOY else "look-alikes "+a[0][:2]].append(z)
    for k,v in G.items(): v=np.array(v); print(f"{k[0]:10s} {k[1]:15s} rep "+" ".join(f"{x:5.1f}" for x in v[:,0])+" | grp "+" ".join(f"{x:5.1f}" for x in v[:,1])+" | alt "+" ".join(f"{x:5.1f}" for x in v[:,2]))
