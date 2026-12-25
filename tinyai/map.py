import json,numpy as np,sys;sys.path[:0]=["tinyai"]
from collections import defaultdict,Counter
from PIL import Image,ImageDraw,ImageFont
R=json.load(open("tinyai/surprise.json")); j=json.load(open("tinyai/zl.json")); meta=j["meta"]; PG=[n for n,_ in j["PG"] if n in R]
F=lambda n,b=0:ImageFont.truetype("C:/Windows/Fonts/"+("segoeuib.ttf" if b else "segoeui.ttf"),n)
UN=str.maketrans({"C":"ch","S":"sh","T":"cth","K":"ckh","P":"cph","F":"cfh"}); ink=(20,20,20); mut=(82,82,80); bg=(252,252,251)
raw=lambda b:sum(b)/len(b)
_by=defaultdict(list)
for n in PG:
    for *_,b in R[n]: _by[min(len(b),9)].append(raw(b))
_by={k:np.sort(v) for k,v in _by.items()}
def sc(b):   # rank among words of the same length, 0 to 1 (the attack asked for this: short words were dark by construction)
    v=_by[min(len(b),9)]; return (np.searchsorted(v,raw(b))+np.searchsorted(v,raw(b),"right"))/2/len(v)
allv=np.array([sc(b) for n in PG for *_,b in R[n]]); lo,hi=.15,1.
ST=[(240,239,236),(250,214,170),(240,150,90),(205,60,45),(95,10,35)]
def col(v):
    t=max(0,min(1,(v-lo)/(hi-lo)))**2.2*(len(ST)-1); i=min(int(t),len(ST)-2); return tuple(int(a+(b-a)*(t-i)) for a,b in zip(ST[i],ST[i+1]))
def legend(d,x,y,w=420):
    for i in range(w): d.line((x+i,y,x+i,y+30),fill=col(lo+(hi-lo)*i/w))
    d.text((x-14,y+15),"expected",font=F(30),fill=ink,anchor="rm"); d.text((x+w+14,y+15),"surprising",font=F(30),fill=ink,anchor="lm")
if __name__=="__main__":
    mean={n:np.mean([sc(b) for *_,b in R[n]]) for n in PG}; big=[n for n in PG if len(R[n])>=60]
    o=sorted(big,key=mean.get); print("least",[(n,round(mean[n],2),meta[n]) for n in o[:6]]); print("most",[(n,round(mean[n],2),meta[n]) for n in o[-8:]])
    for key in("I","L","H"):
        g=defaultdict(list)
        for n in PG: g[meta[n].get(key)].append(sum(sc(b) for *_,b in R[n])); 
        c=Counter(); 
        for n in PG: c[meta[n].get(key)]+=len(R[n])
        print(key,{str(k):(round(sum(v)/c[k],2),c[k]) for k,v in g.items()})
    pos=defaultdict(list)
    fl={n:[(t,e) for _,t,e in L] for n,L in j["PG"]}
    for n in PG:
        last=Counter(); 
        for i,q,w,b in R[n]: last[i]=max(last[i],q)
        for i,q,w,b in R[n]: pos[("first" if q==0 else "last" if q==last[i] else "middle",bool(fl[n][i][0]))].append(sc(b))
    print("place, paragraph top:",{str(k):(round(np.mean(v),2),len(v)) for k,v in pos.items()})
    ws=defaultdict(list)
    for n in PG:
        for i,q,w,b in R[n]: ws[w].append((sum(b),sc(b),n,i+1))
    print("top per sign, 4+ signs:",[(w.translate(UN),n,i,round(s,1)) for s,w,n,i in sorted(((v[1],w,v[2],v[3]) for w,L in ws.items() if len(w)>=4 for v in L),reverse=True)[:25]])
    print("sure:",[(w.translate(UN),len(L),round(np.mean([x[1] for x in L]),2)) for w,L in sorted(ws.items(),key=lambda x:np.mean([v[1] for v in x[1]])) if len(L)>=30][:12])
    print("page sizes",max(max(i for i,*_ in R[n])+1 for n in PG),max(max(q for _,q,_,_ in R[n])+1 for n in PG)); print(PG[:5],Counter(meta[n].get("I") for n in PG))
