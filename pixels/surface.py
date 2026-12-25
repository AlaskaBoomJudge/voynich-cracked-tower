import sys,json; sys.path.insert(0,"pixels")
from cliff2 import *
ALL=[(n,[[w for w in l if w] for l in L]) for n,L in pages]
def ed(a,b):
    p=list(range(len(b)+1))
    for i,x in enumerate(a,1):
        q=[i]
        for j,y in enumerate(b,1): q.append(min(p[j]+1,q[-1]+1,p[j-1]+(x!=y)))
        p=q
    return p[-1]/max(len(a),len(b))
cn=Counter(w for _,L in ALL for l in L for w in l); top=np.log(cn.most_common(1)[0][1]); last={}; pos=0; P=[]
for n,L in ALL:
    rows=[]
    for r,l in enumerate(L):
        row=[]
        for c,w in enumerate(l):
            g=pos-last[w] if w in last else None; last[w]=pos; pos+=1
            up=[ed(w,z) for z in L[r-1][max(0,c-1):c+2]] if r else []
            z=[min(1,(len(w)-1)/8),1-np.log(cn[w])/top,0 if g is None else max(0,1-np.log(max(1,g))/np.log(6000)),1-min(up) if up else 0,1-ed(w,l[c-1]) if c else 0]
            row.append([w.replace("C","ch").replace("S","sh").replace("T","cth").replace("K","ckh").replace("P","cph").replace("F","cfh"),*[int(v) for v in col[w]],*[round(float(v),2) for v in z]])
        if row: rows.append(row)
    if rows: P.append([n,rows])
Q=[(n,[w for l in L for w in l]) for n,L in ALL]; Q=[q for q in Q if len(q[1])>=30]
X=np.array([np.mean([f6[w] for w in q],0) for _,q in Q]); X=X-X.mean(0); X/=np.linalg.norm(X,axis=1,keepdims=True); M=X@X.T; np.fill_diagonal(M,0)
pc=[[int(np.mean([col[w][k] for w in q])) for k in range(3)] for _,q in Q]; pc=np.array(pc,float); pc=(40+210*(pc-pc.min(0))/(pc.max(0)-pc.min(0))).astype(int).tolist()
from scipy.stats import hypergeom
KIND={"H":"plants","P":"jars and roots","B":"bathing","S":"star list","A":"sky charts","Z":"zodiac","C":"circles, map","T":"text only"}
T=[]; prev=None
for n,L in ALL:
    q=[w for l in L for w in l]
    if not q: continue
    m=meta.get(n,{}); c=Counter(q); N0=len(q); v=np.mean([f6[w] for w in q],0)
    rep=round(float(1-sum(1-hypergeom.pmf(0,N0,k,50) for k in c.values())/50),3) if N0>=50 else None
    T.append([n,KIND.get(m.get("I"),"other"),m.get("H","?"),m.get("L","?"),N0,[float(np.mean([col[w][k] for w in q])) for k in range(3)],[rep,round(min(1,N0/500),3),round(float(np.mean([cn[w]==1 for w in q])),3),round(float(np.mean([len(w) for w in q])),2)]])
print(Counter(x[1] for x in T),[x[0] for x in T if x[1]=="other"],Counter(x[2] for x in T)); r=sorted((x for x in T if x[6][0] is not None),key=lambda x:x[6][0]); print("repeats least",[(x[0],x[1],x[6][0]) for x in r[:6]],"most",[(x[0],x[1],x[6][0]) for x in r[-8:]])
for k in dict.fromkeys(x[1] for x in T): z=[x[6][0] for x in T if x[1]==k and x[6][0] is not None]; print(k,len(z),round(float(np.mean(z)),3) if z else "")
D=json.dumps({"T":T,"P":P,"N":[n for n,_ in Q],"M":[[round(float(v),2) for v in r] for r in M],"C":pc},separators=(",",":"))
open("pixels/voynich_3d.html","w",encoding="utf8").write(open("pixels/surface_page.html",encoding="utf8").read().replace("/*DATA*/null",D)); print(len(D)//1024,"KB",len(P),"pages",pos,"words")
