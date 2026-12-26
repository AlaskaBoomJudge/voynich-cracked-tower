"""Old or new registration, page by page: take the one where the sign finder fits the ink better. Then align everything again."""
from align import *
ZL=loci("data/raw/zl/ZL3b-n.txt"); BL=voy.boxlines()
def go(a):
    p,m,lab,mod=a; o,adv=strips(p,m,ZL,BL); return p,lab,o,[one((r,mod)) for r in o]
def qual(A):
    f=[]
    for o in A:
        if o and len(o["bx"])==len(o["W"]):
            k=np.cumsum([0]+[len(x[0]) for x in o["W"]]); f+=[abs(o["st"][k[i]]-o["bx"][i])>U for i in range(len(o["W"]))]
    return (np.mean([x for o in A if o for x in o["sig"]]) if any(A) else -99, np.mean(f) if f else 1)
if __name__=="__main__":
    mod=pickle.load(open("squeeze/model.pkl","rb")); old=pages(); new=json.load(open("squeeze/registration.json")); J=[]
    for p in new:
        if p in ZL: J+=[(p,new[p],"new",mod),(p,old[p],"old",mod)]
    T=defaultdict(dict)
    with Pool(3) as q:
        for p,l,o,A in q.imap(go,J): T[p][l]=(o,A)
    S=[];AA=[];rep=[]
    for p,t in T.items():
        a,b=qual(t["new"][1]),qual(t["old"][1]); l="new" if a[0]-4*a[1]>=b[0]-4*b[1] else "old"; o,A=t[l]; S+=o; AA+=[x for x in A if x]; rep.append((p,l,round(float(b[0]),1),round(float(b[1]),2),round(float(a[0]),1),round(float(a[1]),2)))
    for r in rep:
        if r[3]>.1 or r[5]>.1: print(r)
    print(Counter(r[1] for r in rep),"lines",len(S),len(AA)); pickle.dump(S,open("squeeze/strips.pkl","wb")); pickle.dump(AA,open("squeeze/aligned.pkl","wb")); json.dump({r[0]:r[1:] for r in rep},open("squeeze/registration_choice.json","w"))
