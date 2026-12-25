# ordinary meaningful book: does subject per page give the same cliff?
import sys; sys.path.insert(0,"pixels/attack_numbers")
from lib import *
import copy
PG=load("data/raw/zl/ZL3b-n.txt"); M=metas(PG); o=prep(PG,M); h=np.array([g[0] for g in o.g]); A=np.array([g[1] for g in o.g]); I=np.array([g[2] for g in o.g]); ok=np.isin(A,["A","B"])
MK={"scribe 1":ok&(h=="1"),"scribes 2+3":ok&np.isin(h,["2","3"]),"bathing":ok&(h=="2")&(I=="B"),"stars":ok&(h=="3")&(I=="S")}
E=[[]]
for l in open("data/raw/medieval_books/castilian_lapidario_alfonso_x.txt",encoding="utf8"):
    if re.match(r" *De ?la piedra",l): E.append([])
    E[-1]+=re.findall(r"[^\W\d_]+",l.lower())
E=[e for e in E[1:] if len(e)>=120]; allw=[w for e in E for w in e]; print(len(E),"stones",len(allw),"words, median",np.median([len(e) for e in E]))
full={p["i"]:p for p in PG}
def pour(kind,off):
    W=[];k=off;i=off*131;j=0;last=None;buf=[]
    for u in range(len(o.W)):
        n=len(o.W[u])
        if kind=="stone":
            if o.page[u]!=last: k+=1; buf=list(E[k%len(E)]); last=o.page[u]
            while len(buf)<n: k+=1; buf+=E[k%len(E)]
            W.append(buf[:n]); buf=buf[n:]
        else: W.append([allw[(i+q)%len(allw)] for q in range(n)]); i+=n
    return W
for kind in("stone","running"):
    R={k:[] for k in MK}
    for off in(0,37,90,150,211,290):
        z=prep(PG,M,W=pour(kind,off),base=copy.copy(o))
        for k,m in MK.items(): R[k].append([est(z,table(z,m,PG,ident_out=x),far(z,m,x)) for x in(False,True)])
    for k,v in R.items(): v=np.array(v); print("Castilian lapidary",kind,k,"same",np.median(v[:,0,0]*1000).round(1),"jump",(v[:,0,2]*1000).round(1),"cliff",v[:,0,3].round(2),"| identical words out: jump",(v[:,1,2]*1000).round(1),"cliff",v[:,1,3].round(2),flush=True)
