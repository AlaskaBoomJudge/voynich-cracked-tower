import ring
from ring import *
class Half(Group):
    def __init__(s,which):
        P=[]
        for p in load(which):
            if GR["23B"](p):
                L=p["L"]; h=len(L)//2
                for i,q in enumerate((L[:h],L[h:])):
                    if sum(map(len,q))>=30 and len(q)>1: P.append({**p,"name":p["name"]+"ab"[i],"L":q})
        o=ring.load; ring.load=lambda w:P; Group.__init__(s,which,"23B"); ring.load=o; s.name="23Bh"
if __name__=="__main__":
    import practice
    practice.C["23Bh"]=Half("ZL"); print(practice.C["23Bh"].n)
