"""Cut the line strips again with the final page maps (the maker's strips.pkl is gone); saved only in this folder."""
import sys; sys.path.insert(0,"squeeze")
from lib import *
from multiprocessing import Pool
ZL=loci("data/raw/zl/ZL3b-n.txt"); BL=voy.boxlines()
def go(a):
    p,m=a; o,_=strips(p,m,ZL,BL); return [{k:r[k] for k in("p","line","loc","kind","G","z","X0")} for r in o]
if __name__=="__main__":
    old=pages(); new=json.load(open("squeeze/registration.json")); ch=json.load(open("squeeze/registration_choice.json")); F=json.load(open("squeeze/repaired.json")); rc=json.load(open("squeeze/repair_choice.json"))
    J=[(p,F[p] if rc.get(p) else (new if c[0]=="new" else old)[p]) for p,c in ch.items()]; S=[]
    with Pool(3) as q:
        for o in q.imap(go,J): S+=o
    for r in S: r["G"]=r["G"].astype(np.float16)
    pickle.dump(S,open("squeeze/attack/strips.pkl","wb")); print(len(S))
