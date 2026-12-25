from ev import *; from run1 import fold,go; import multiprocessing as mp, pickle, time, crf
V={"positions only":dict(templ=[],dense=[]),"neighbour tables only, no positions, no likeness term":dict(pos=False,dense=[]),"neighbour tables + likeness, no positions":dict(pos=False),"only likeness/sameness terms + positions":dict(templ=[]),"end-to-start table only (l2,f2)+(l1,f1), no positions":dict(templ=[("l1","f1"),("l2","f2")],pos=False,dense=[])}
if __name__=="__main__":
    P=mp.Pool(6); D={}
    for k,kw in V.items():
        # dense functions are lambdas: pass by flag
        t=time.time(); D[k]=go(P,"ZL",25,(1.,1.3) if kw.get("templ",1) else (1.,),False,kw)[0]
        for s,v in D[k].items(): report(f"ZL {k} x{s}",[(w,p,q.astype(int)) for w,p,q in v])
        print(round(time.time()-t),flush=True)
    for nm in ("IT","RF"):
        r=go(P,nm,25,(1.,1.3))[0]; D[nm]=r
        for s,v in r.items(): v=[(w,p,q.astype(int)) for w,p,q in v]; report(f"{nm} full x{s}",v); infos(v)
    pickle.dump(D,open("d2.pkl","wb"))
