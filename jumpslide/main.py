import sys; sys.path[:0]=["jumpslide"]
from run import *
if __name__=="__main__":
    a=sys.argv[1]
    if a=="cal":
        o=tests(Text(ZL),0,300); q=lambda o:(o["C"]["page"]*1e3,np.nanmean([o["C"][k] for k in("turn","fold")])*1e3,o["fade5"]["c"].round(4)*1e3)
        print("NEED",NEED,"books",len(OKB)); print("ZL",{k:round(v*1e3,2) for k,v in o["C"].items()},o["fade5"]["c"]*1e3)
        J=[((u,s),("cipher",u,s,"key",None),k) for u in("page","sheet") for s in(.15,.3,.45,.6) for k in range(5)]+[(("one",0),("cipher",None,0,"key",None),k) for k in range(5)]+[((x,c),("copier",x,c),k) for x in("page","carry","fresh","list") for c in(.3,.5,.7,.85) for k in range(5)]+[(("drift",u),("cipher",u,.42,"drift",None),k) for u in(12,40,160) for k in range(5)]
        R=defaultdict(list)
        with PPE(5) as p:
            for l,k,r in p.map(job,J):
                if isinstance(r,str): print(r); break
                R[l].append(r)
        for l,r in R.items(): print(l,"page %.2f far %.2f"%(1e3*np.mean([x["C"]["page"] for x in r]),1e3*np.mean([x["C"]["far"] for x in r])),"by distance",(1e3*np.mean([x["fade5"]["c"] for x in r],0)).round(2))
    if a=="known":
        n=int(sys.argv[2]); J=[(l,s,k) for k in range(n) for l,s in KINDS.items()]; R=defaultdict(list)
        with PPE(5) as p:
            for l,k,r in p.map(job,J,chunksize=4):
                if isinstance(r,str): print(l,k,r,flush=True); continue
                R[l].append((k,r))
        pickle.dump(dict(R),open("jumpslide/known.pkl","wb")); print({l:len(x) for l,x in R.items()})
    if a=="voynich":
        o={}
        for src in("ZL","IT"):
            for use in("both","pairs","choices"): o[src,use]=tests(Text(load(src),use=use),1,5000,2000 if use=="both" else 0)
        pickle.dump(o,open("jumpslide/voynich.pkl","wb"))
