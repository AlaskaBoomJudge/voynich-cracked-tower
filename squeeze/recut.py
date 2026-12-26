"""Cut the repaired pages again; keep the repair where the signs fit better."""
from align import *
from choose import qual
ZL=loci("data/raw/zl/ZL3b-n.txt"); BL=voy.boxlines()
def go(a):
    p,m,mod=a; o,_=strips(p,m,ZL,BL); return p,o,[one((r,mod)) for r in o]
if __name__=="__main__":
    mod=pickle.load(open("squeeze/model.pkl","rb")); F=json.load(open("squeeze/repaired.json")); S=pickle.load(open("squeeze/strips.pkl","rb")); A=pickle.load(open("squeeze/aligned.pkl","rb")); log={}
    with Pool(3) as q:
        for p,o,a in q.imap_unordered(go,[(p,m,mod) for p,m in F.items()]):
            old=[x for x in A if x["p"]==p]; q0,q1=(qual(old) if old else (-99,1)),(qual(a) if a else (-99,1)); ok=bool(q1[0]-4*q1[1]>q0[0]-4*q0[1]); log[p]=ok; print(p,len(o),np.round(q0,2),np.round(q1,2),"repaired" if ok else "kept old",flush=True)
            if ok: S=[r for r in S if r["p"]!=p]+o
    pickle.dump(S,open("squeeze/strips.pkl","wb")); json.dump(log,open("squeeze/repair_choice.json","w"))
