from mp import *; from multiprocessing import Pool
# odd leftover: one sign held, whole book; and one sign held, scribes' halves; combination of mild faults on one-form books
BO=D["B"]
def job(a):
    k,n,kw=a
    if k=="mild": s=spaces(dress(BO[n],1,81,.2),.05,82); return a,score(s,seed=3)[0]
    if k=="mild7": s=spaces(dress(BO[n],7,81,.2),.05,82); return a,score(s,seed=3)[0]
    if k=="scr": b=[w for x in lay(BO[n]) for w in random.Random(1).sample(x,len(x))]; return a,score(dress(b,1,83),seed=3)[0]
    if k=="nt": pass
if __name__=="__main__":
    G=collections.defaultdict(list)
    with Pool(5) as p:
        for a,z in p.imap(job,[(k,n,{}) for k in("mild","mild7","scr") for n in BO]): G[a[0]].append(z)
    for k,v in G.items(): v=np.array(v); print(k,"rep",v[:,0].round(1),"grp",v[:,1].round(1),"alt",v[:,2].round(1),"both like Voynich",((v[:,1]<2)&(v[:,0]<2.8)).sum())
