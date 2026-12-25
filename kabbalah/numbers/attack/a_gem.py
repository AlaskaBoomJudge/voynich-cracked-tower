"""Attack on part 2: other sums the study missed. Sums of 2 or 3 words; letters spelled out (milui); sums poured the same way, same marks"""
import sys; sys.path[:0]=["kabbalah/numbers","pixels","numerals"]
from gem import *
MIL=dict(zip("אבגדהוזחטיכלמנסעפצקרשת","אלפ בית גימל דלת הי ויו זינ חית טית יוד כפ למד ממ נונ סמכ עינ פי צדי קופ ריש שינ תיו".split()))
if __name__=="__main__":
    V=voy(); N=36000; H=hebrew()[:N]; L=book("latin_herbarium_egerton747")[2000:2000+N]; g=lambda w:sum(VAL[c] for c in w); t=lambda w:sum(LT.get(c,3) for c in w); mil=lambda w:sum(g(MIL[c]) for c in w)
    grp=lambda x,k:[sum(x[i:i+k]) for i in range(0,len(x)-k+1,k)]
    S={"Hebrew 1 word":[g(w) for w in H],"Hebrew 2 words":grp([g(w) for w in H],2),"Hebrew 3 words":grp([g(w) for w in H],3),"Hebrew spelled-out letters":[mil(w) for w in H],"Latin 2 words":grp([t(w) for w in L],2),"Latin 3 words":grp([t(w) for w in L],3)}
    print({k:(len(x),max(x)) for k,x in S.items()}); J=[]
    for h in "123":
        flat=[w for _,L_ in V[h] for l in L_ for w in l]; m=len(flat); D,vn=notation(flat); J.append(("VOYNICH",h,V[h]))
        for n,x in S.items(): J+=[(n+", Hebrew no.",h,pour(V[h],[heb(z) for z in x[:m]])),(n+", Voy. digits",h,pour(V[h],[vn(z) for z in x[:m]]))]
        for sg in range(8): J.append((f"chain {sg}",h,pour(V[h],chain(flat,m,50*sg+int(h)))))
    with Pool(2) as p: R=p.map(job,J,chunksize=1)
    v={h:next(r for n,k,r in R if k==h and n=="VOYNICH") for h in "123"}; lo=[];hi=[]
    for i in range(18):
        x=[v[h][i] for h in "123"]; a,b=min(x),max(x)
        if i==10: a,b=-9,.03
        elif i==0: a,b=1-(1-a)*1.5,1-(1-b)/1.5
        else: a,b=(a/1.5 if a>0 else a*1.5),(b*1.5 if b>0 else b/1.5)
        lo.append(a);hi.append(b)
    for n in dict.fromkeys(n for n,_,_ in R):
        for m,h,r in R:
            if m==n: ok=[a<=x<=b for a,x,b in zip(lo,r,hi)]; c=[i for i in range(18) if i not in(13,15)]; print(f"{n+' '+h:<42}"+" ".join(f"{x:.3g}" for x in r)+f" | met {sum(ok[i] for i in c)}; missed {[i+1 for i in c if not ok[i]]}")
