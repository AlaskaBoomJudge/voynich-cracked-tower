from lib import *
from multiprocessing import Pool
ZL=loci("data/raw/zl/ZL3b-n.txt"); BL=voy.boxlines()
def go(a):
    p,m=a
    try: o,adv=strips(p,m,ZL,BL); return p,o,adv
    except Exception as e: return p,repr(e),None
if __name__=="__main__":
    P=[(p,m) for p,m in pages().items() if p in ZL and os.path.exists(photo(p)[0])]
    if len(sys.argv)>1: P=[x for x in P if x[0] in sys.argv[1:]]
    R=[]
    with Pool(3) as q:
        for p,o,adv in q.imap(go,P):
            if isinstance(o,str): print(p,o); continue
            print(p,len(o),"of",len(ZL[p]),adv and round(adv,1),end="; ",flush=True); R+=o
    pickle.dump(R,open("squeeze/strips.pkl" if len(sys.argv)<2 else "squeeze/try.pkl","wb")); print("\nlines",len(R))
