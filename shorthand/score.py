"""Marks by the preset rule. score.py [alphabet]"""
import json,sys
import numpy as np
from facts import NAMES
CHOOSE=["Egerton","Platearius","Scot","Colours"]; KEEP=["Bacon","Macer","Lapidary"]
R=json.load(open("shorthand/run1.json")); s=np.array(json.load(open("shorthand/noise.json"))["noise"]); al=sys.argv[1] if len(sys.argv)>1 else "main"
v=lambda k:np.array(R[k]["v"],float)
VO=np.array([[v(f"V|{al}|{tr}|{h}") for tr in("ZL","IT")] for h in "123"]) # scribe, reading, fact
def rng(ex=None): q=VO[[i for i in range(3) if i!=ex]].reshape(-1,21); return np.nanmin(q,0),np.nanmax(q,0)
def mark(x,ex=None): # 2 inside 1 near 0 outside -1 cannot say
    lo,hi=rng(ex); d=np.maximum(np.maximum(lo-x,x-hi),0); m=np.where(d<=s,2,np.where(d<=s+np.maximum(2*s,hi-lo),1,0)); return np.where(np.isnan(x),-1,m)
def side(x,ex=None): lo,hi=rng(ex); return np.where(x>hi,"+",np.where(x<lo,"-"," "))
def recs(p="R"): return list(dict.fromkeys(k.split("|")[1] for k in R if k.startswith(p+"|")))
def med(n,W=CHOOSE,p="R"): return np.nanmedian([v(f"{p}|{n}|{b}") for b in W],0)
G="·~X?"
sh=lambda m,x:" ".join("?" if a<0 else {2:"I",1:"n"+b,0:"X"+b}[a].ljust(2) if a!=2 else "I " for a,b in zip(m,side(x)))
cnt=lambda m:((m==2).sum(),(m==1).sum(),(m==0).sum(),(m<0).sum())
if __name__=="__main__":
    lo,hi=rng(); print("alphabet",al); print(f"{'fact':26s}{'low':>8s}{'high':>8s}{'noise':>8s}   ZL1    IT1    ZL2    IT2    ZL3    IT3")
    for i,n in enumerate(NAMES): print(f"{i+1:2d} {n:23s}{lo[i]:8.3f}{hi[i]:8.3f}{s[i]:8.3f} "+" ".join(f"{x:7.3f}" for x in VO[:,:,i].ravel()))
    print("\ncolumns: facts 1-21; I inside, n near, X outside, + above, - below. Counts inside/near/outside/cannot say")
    print(" "*46+" ".join(f"{i:2d}" for i in range(1,22)))
    row=lambda n,x,ex=None:print(f"{n[:33]:34s}{'/'.join(map(str,cnt(mark(x,ex)))):12s}"+" ".join("? " if a<0 else {2:"I ",1:"n"+b,0:"X"+b}[int(a)] for a,b in zip(mark(x,ex),side(x,ex))))
    for i in range(3): row(f"Voynich scribe {i+1} v other two",np.nanmean(VO[i],0),i)
    for k in R:
        if k[:2] in("F|","S|"): row(k[2:].replace("|"," "),v(k))
    T={}
    for n in recs(): x=med(n); T[n]=mark(x); row(n,x)
    ms=np.array([T[n] for n in T if n!="Unshortened"]); names=[n for n in T if n!="Unshortened"]; c=(ms==2).sum(1); o=(ms==0).sum(1); order=sorted(range(len(names)),key=lambda i:(-c[i],o[i])); best=[names[i] for i in order[:3]]
    print("\nshortening recipes:",len(names),"| best three:",[(names[i],int(c[i]),int(o[i])) for i in order[:3]],"| unshortened inside:",int((T["Unshortened"]==2).sum()))
    r=np.random.default_rng(0); Q=[]
    for _ in range(2000): Q.append((np.array([r.permutation(ms[:,j]) for j in range(21)])==2).sum(0).max())
    print("best count if marks are dealt at random:",np.percentile(Q,[2.5,50,97.5]),"share >= winner",np.mean(np.array(Q)>=c.max()))
    print("\nfact: recipes inside / near / outside; unshortened mark; recipe-medians low..high")
    allx=np.array([med(n) for n in names])
    for j,n in enumerate(NAMES): print(f"{j+1:2d} {n:26s}{(ms[:,j]==2).sum():3d}{(ms[:,j]==1).sum():4d}{(ms[:,j]==0).sum():4d}  plain {G[::-1][T['Unshortened'][j]+1] if 0 else {2:'inside',1:'near',0:'OUTSIDE',-1:'?'}[int(T['Unshortened'][j])]:8s} {np.nanmin(allx[:,j]):7.2f}..{np.nanmax(allx[:,j]):6.2f}")
    print("\nkept-back works, best three:")
    for n in best:
        for b in KEEP: row(f"{n[:24]} {b}",v(f"R|{n}|{b}"))
        row(n[:24]+" kept median",med(n,KEEP))
    json.dump(dict(best=best),open(f"shorthand/best_{al}.json","w"))
