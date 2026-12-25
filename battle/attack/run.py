"""run.py OUT BASE N rounds... : fresh texts, every single measure kept (battle kept only means)"""
from lib import *
if __name__=="__main__":
    out,base_,n=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); rs=sys.argv[4:]; t0=time.time()
    with ProcessPoolExecutor(3) as pool: S,R,F=prepare(pool,rs)
    J=[(c,r,base_+i,None) for r in rs for c in C1 for i in range(n)]; M=defaultdict(list); Cp=defaultdict(list)
    with ProcessPoolExecutor(3,initializer=init,initargs=(S,F)) as pool:
        for nme,r,s,m,c,ok,_ in pool.map(job,J,chunksize=3):
            M[nme,r].append(m); assert ok
            if c: Cp[nme,r].append(c)
    pickle.dump(dict(M=dict(M),R=R,S=S,Cp=dict(Cp)),open(A/out,"wb"))
    for r in rs: print(r,{c:round(board(R[r],M[c,r])["total"],1) for c in C1},"real",round(board(R[r],[{k:v[2] for k,v in R[r].items()}])["total"],1),flush=True)
    print("ALL",{c:round(np.mean([board(R[r],M[c,r])["total"] for r in rs]),1) for c in C1},round(time.time()-t0),"s")
