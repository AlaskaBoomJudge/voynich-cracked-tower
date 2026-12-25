"""own pouring code: fixed texts with other tidy habits, in scribe 3's shapes. reports link, evenness, broken-word excess"""
import sys; sys.path.insert(0,"..")
import random, numpy as np, score
from collections import Counter
from voy import build
from practice import shape,stream
o,inf=build("ZL","3","S"); med,gap,res=inf["med"],inf["gap"],inf["resid"]; sh=shape(o,med); r=random.Random(3)
def pour(txt,rule,edge=6.):
    w,W=txt; k=r.randrange(5000); out=[]
    for pg in sh:
        LL=[]
        for i,(E,S,en,dr) in enumerate(zip(pg["E"],pg["S"],pg["end"],pg["draw"])):
            if E!=E or S!=S or E-S<2.5*med: LL.append(dict(L=np.nan,R=np.nan,C=0,W=0,end=True,draw=True,ok=False,words=["?"])); continue
            f=pg["scale"]*(1+r.gauss(0,.015)); pos=S; nat=[]; ws=[]
            while 1:
                a,x=w[k%len(w)],W[k%len(w)]; room=E-pos; y=f*x
                if nat and y>room:
                    if rule=="tight" and y>room+12+r.gauss(0,8): break
                    if rule=="nearest" and y-room>room: break         # squeeze it in if that is closer to the edge than stopping
                    if rule=="shorten" and y>room+8:                  # abbreviate the last word if some of it fits
                        if room<.35*y or len(a)<3: break
                        c=max(1,int(len(a)*room/y)); nat.append(x*room/y); ws.append(a[:c]+"@"); pos+=room+gap; k+=1; break
                    if rule=="plan" and y-room>room+r.gauss(0,.5*med): break
                k+=1; nat.append(x); ws.append(a); pos+=max(3,y+r.gauss(0,res))+gap
            over=pos-gap-E; R=E+.4*over+r.gauss(0,edge); g=lambda z:3*round(z/3)
            LL.append(dict(L=g(S),R=g(R),C=pg["scale"]*sum(nat)+gap*(len(nat)-1),W=pg["scale"]*nat[0],end=en,draw=dr,ok=not dr,words=ws))
        out.append(dict(page=pg["page"],sheet=pg["sheet"],lines=LL))
    return out
T=score.table(o,med); print("Voynich sd P %.1f N %.1f M %.1f r %.3f"%(T[:,2].std()*med,T[:,3].std()*med,(T[:,2]+T[:,3]).std()*med,score.link(T)))
for rule in("tight","nearest","plan","shorten"):
    Z=[];fd=0
    for i in range(24):
        pg=pour(stream(("selfcopy","seam","latin","italian")[i%4],inf["nat"],med,r),rule); T=score.table(pg,med); f=score.full(T,[x["sheet"] for x in pg],199,i); fd+=f["p"]<=.01; Z.append((f["r"],T[:,2].std()*med,T[:,3].std()*med))
    Z=np.array(Z); print(rule,"r mean %.3f range %.3f to %.3f found %d/24 | sd P %.1f N %.1f"%(Z[:,0].mean(),Z[:,0].min(),Z[:,0].max(),fd,Z[:,1].mean(),Z[:,2].mean()),flush=True)
