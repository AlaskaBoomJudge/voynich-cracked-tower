"""Does a bigger or more mixed guide help when the hidden text stays at Voynich size? Rule: FUZZY_PROTOCOL.md"""
from votecheck import *
def sample(secs,n,seed=1):
    """random stretches of about 3,000 words until n words"""
    ch=[];cur=[];k=0
    for a,x in secs:
        cur.append((a,x)); k+=len(x)
        if k>=3000: ch.append(cur); cur=[];k=0
    if cur: ch.append(cur)
    r=random.Random(seed); r.shuffle(ch); o=[];t=0
    for c in ch:
        if t>=n: break
        for a,x in c: o.append((a,x)); t+=len(x)
    return cut(o,n)
size=lambda s:sum(len(x) for _,x in s)
if __name__=="__main__":
    A={"Pliny":pl(),"Celsus":P("celsus*.tess")+ISI(),"Columella":P("columella*.tess"),"Livy":P("exam/livy*.tess"),"Jerome":P("exam/jerome*.tess")}; H={"Columella":cut(A["Columella"],21700),"Livy":cut(A["Livy"],21700),"Jerome":cut(A["Jerome"],21700)}; B=old("Latin")
    with Pool(int(sys.argv[1])) as p:
        for h,s in H.items():
            mix=[x for a,v in A.items() if a!=h for x in v]; big=10**9; hs,K=disguise(s,7); T=S(hs,130); print(f"\nhidden {h}, {size(s)} words",flush=True)
            for nm,g in(("mixed 30,000",sample(mix,30000)),("mixed 100,000",sample(mix,100000)),("mixed 300,000",sample(mix,300000)),("mixed, all",mix),("Bible 30,000",sample(B,30000)),("Bible 300,000",sample(B,300000)),("everything",mix+B)):
                G=S(g,220); R=full(T,G,p,seed=1,islands=8,n0=40); gs=set(G.names); q=[K[w]==G.names[j] for w,j in list(zip(T.names,R[0][1]))[:100] if K[w] in gs]; print(f"   guide {nm:14s} ({size(g):9,d} words): right {sum(q)} of {len(q)} = {100*np.mean(q):.0f}%",flush=True)
        AG=autogroups("Latin")
        for l in("Italian","German"):
            hs,K=disguise(gospel(l,21700),7); T=S(hs,130); nm=[K[x] for x in T.names]; print(f"\nhidden {l} gospels, Latin guide",flush=True)
            for k in(30000,100000,10**9): g=sample(B,k); G=S(g,220); R=full(T,G,p,seed=1,islands=8,n0=40); print(f"   {size(g):9,d} words: {score(nm,votes(T,G,R,AG),LAB[l])}",flush=True)
