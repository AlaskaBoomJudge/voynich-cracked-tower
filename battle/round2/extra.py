"""ADDED AFTER SCORES WERE SEEN: (1) the detective without paragraph marks and without any line or paragraph features, (2) without the sign tables (only neighbors and page sums)"""
from store import *; import judge2 as J2; from detective import *
def job(a):
    i,r=a; gr,Fr=J2.real(r,False,False); o=[[],[]]
    for t in get(i,r)[:15]:
        gf,Ff=J2.F_(t,False,False); S_=Space(Fr+Ff); A,C=S_(Fr),S_(Ff); o[0].append(total(loso(A,gr,C,gf,S_.fam,.3,keep=S_.fam!=4))); o[1].append(total(loso(A,gr,C,gf,S_.fam,.3,keep=S_.fam>=5)))
    return i,r,[100*np.mean(x) for x in o]
if __name__=="__main__":
    D=defaultdict(list)
    with ProcessPoolExecutor(3) as p:
        for i,r,v in p.map(job,[(i,r) for i in ["REAL"]+RANKED for r in ROUNDS]): D[i].append(v)
    for i in sorted(D,key=lambda i:np.mean([v[0] for v in D[i]])): x=np.array(D[i]); print(f"{LABEL[i]:34s} no line or paragraph features {x[:,0].mean():5.1f} {x[:,0].round().astype(int).tolist()} | only neighbors and page sums {x[:,1].mean():5.1f} {x[:,1].round().astype(int).tolist()}")
