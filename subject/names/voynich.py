from core import *; from practice import look,show; from early import early
import core
core.KEY["front"]=lambda w: w[1:] if len(w)>=4 else w
def plant(U,rng,share,k):
    """a new made-up name put over k random words of a share of the pages, first use in the first five words"""
    U=[list(u) for u in U]
    for j in range(len(U)):
        if rng.random()<share:
            p=[int(rng.integers(5))]+[int(x) for x in rng.choice(np.arange(5,len(U[j])),k-1,replace=False)]
            for x in p: U[j][x]=f"#{j}"
    return U
if __name__=="__main__":
    import sys
    for si,sec in enumerate(SEC):
        if len(sys.argv)>1 and str(si) not in sys.argv[1:]: continue
        U,ids=voynich(*SEC[sec]); unit=SEC[sec][3]; G=groups(ids,unit); D={"page":40,"par":20}[unit]; r=np.random.default_rng([5,si]); A=[list(range(len(U)))]
        show(sec,U,look(U,G,D,r,R=1000,B=10000))
        for l in("stem","front"): print(f"      borders, {l:11s} {border(U,A,D,r,10000,l)}   leaf {border(U,G,D,r,10000,l)}")
        print("      first five          ",np.round(early(U),2)); s=specials(U,"exact",2); s.sort(key=lambda x:-x[4]); print("      strongest           "," ".join(f"{ids[j]}:{w}({n}/{N})" for j,w,n,N,_,_,_ in s[:14]))
        print("      planted names, share of 12 trials that pass 0.008 on borders:"," ".join(f"{int(100*a)}% of pages x{k}: {np.mean([border(plant(U,r,a,k),A,D,r,1000)[2]<=.008 for _ in range(12)]):.2f};" for k in(2,3,4) for a in(.3,.6,1)),flush=True)
