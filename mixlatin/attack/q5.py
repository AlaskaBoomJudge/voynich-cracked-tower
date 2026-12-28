"""The sharper measure (picked on build texts, see pick.txt) on runs, whole lines and 100% shortened Latin; and how much could be seen at all if the real words were KNOWN (scattered cases)."""
from q4dev import *; from q4 import far; from q2 import plant
def job(n):
    if n[0]=="fresh": _,F,k,s,mix,c,i=n; L=plant(mx.base("ZL") if F=="ZL" else mx.jackdaw(i) if i%2 else mx.kestrel(i),k,s,mix,c,i)
    else: L=mx.make(tuple(n),"kept")
    t=Text(L,K=300); o=dict(n=n,z=stats_(t,LG[2][1])[5],late=None)
    if n[0]=="fresh" and n[4]=="one": o["known"]=far(t,(1,),tok=np.array([b for x in L for b in x["real"]]))
    return o
if __name__=="__main__":
    from multiprocessing import Pool
    J=[("case","none",h,1,"all",i) for h in("own","voy") for i in range(40,52)]+[("case",f,h,s,x,i) for i in range(40,43) for f in("writers","shuffled") for h in("own","voy") for s in(.25,.5) for x in("runs","lines")]+[("fresh",F,k,s,x,c,40) for c in("u1","ucap20") for F in("ZL","writers") for s in(.25,.5) for x in("runs","lines") for k in range(3) if not(k==0 and s==.5)]+[("fresh","ZL",k,.25,"one",c,40) for c in("u1","ucap20","u4","u8") for k in range(3)]
    with Pool(4) as P, open("mixlatin/attack/q5.jsonl","w") as g:
        for o in P.imap_unordered(job,J): g.write(json.dumps(o)+"\n"); g.flush()
