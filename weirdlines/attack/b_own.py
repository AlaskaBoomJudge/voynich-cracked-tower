from own import *
B=int(sys.argv[1]); TG={"f111v.33":"crowd","f113v.22":"repeats","f114r.14":"home","f75r.38":"repeats","f102r2.3":"crowd"}
def big(s,T): # share of books holding any line at least this odd
    return T.max(1)
for f in("ZL","IT"):
    for nul in("S1","S2","S3"):
        L=load(f); s=Bk(L,nul); s.home_setup(); I=np.arange(s.N+1); rng=np.random.default_rng(77); ids=[x["id"] for x in L]
        for k in("repeats","crowd","home"):
            fn=getattr(s,k); T=fn(I); arg=s.arg.copy() if k=="crowd" else None; ha=s.harg.copy() if k=="home" else None
            st=s.og if k=="home" else None
            nb=B if k!="crowd" else B//2; M=np.zeros(nb); cnt=np.zeros(nb)
            top=np.argsort(-T)[:8]; tv=np.sort(T)[::-1]; C10=[]
            for b in range(nb):
                R=fn(s.perm(rng)); M[b]=R.max(); C10.append(np.sort(R)[::-1][:60])
            C10=np.array(C10); E=lambda t:(C10>=t-1e-6).sum(1).mean()
            # number of real lines at E<=1
            n1=0
            while n1<59 and E(tv[n1])<=1: n1+=1
            thr=np.sort(C10.ravel())[::-1][nb-1]; ex=(C10>thr).sum(1)
            print(f"{f} {nul} {k}: books {nb}; lines at once-per-book level {n1}, 95% of lucky books have {np.percentile(ex,95):.0f} or fewer, max {ex.max()}",flush=True)
            for i in top: print("    ",ids[i],"score %.2f"%T[i],"share of books with any such line %.4f"%np.mean(M>=T[i]-1e-6),(s.un[arg[i]] if k=="crowd" else s.G[ha[i]] if k=="home" else ""))
            for t,kk in TG.items():
                i=ids.index(t)
                if kk==k and i not in top: print("     *",t,"rank",(T>T[i]).sum()+1,"share %.4f"%np.mean(M>=T[i]-1e-6))
