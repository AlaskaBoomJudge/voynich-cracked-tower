"""Do A and B make the clumps in the Voynich word map? (user's question 2026-12-24)"""
import sys,os; sys.path.insert(0,"pixels"); sys.path.insert(0,"guides")
from dig import PG,meta
from collections import Counter
from maps import *
from voyrun import vtext
c={"A":Counter(),"B":Counter()}
for n,L in PG:
    s=(meta.get(n,{}) or {}).get("L")
    if s in c:
        for l in L: c[s].update(l[0])
NA,NB=sum(c["A"].values()),sum(c["B"].values()); lean=lambda w:np.log2((1000*c["B"][w]/NB+.3)/(1000*c["A"][w]/NA+.3))
if __name__=="__main__":
    im=Image.new("RGB",(3000,1560),"#ffffff"); d=ImageDraw.Draw(im); d.text((60,34),"Are the clumps just A and B?",font=F(56,1),fill=INK); d.text((60,112),"The 70 commonest words, placed by the company they keep. Colour: which style uses the word more.",font=F(32),fill=SEC)
    COL.update({"g":"#e0569b","v":"#2f9e44"}); legend(d,60,170,[("g","mostly A (2x or more)"),("v","mostly B (2x or more)"),(None,"both")])
    for q,(sc,t) in enumerate((("123","Whole book, A and B together"),("23","B only (scribes 2 and 3)"),("1","A only (scribe 1)"))):
        T,X=emb(vtext("ZL",sc),70,25); n=T.names; l=np.array([lean(w) for w in n]); D=dist(X); J=np.eye(len(n))-1/len(n); w,v=np.linalg.eigh(-.5*J@D**2@J); o=np.argsort(-w); ax=v[:,o[:3]]
        st={"A/B lean":l,"starts q":np.array([x[0]=="q" for x in n])*1.,"starts C/S":np.array([x[0] in "CS" for x in n])*1.,"starts o/a":np.array([x[0] in "oa" for x in n])*1.,"ends y":np.array([x[-1]=="y" for x in n])*1.,"ends n":np.array([x[-1]=="n" for x in n])*1.,"ends l/r":np.array([x[-1] in"lr" for x in n])*1.}
        print("\n"+t,"; share of spread on first 3 axes",(w[o[:3]]/w[w>0].sum()).round(2)); 
        for k,a in st.items(): print(f"  {k:11s} |corr| with axes 1-3:",[abs(round(float(np.corrcoef(a,ax[:,i])[0,1]),2)) for i in range(3)])
        g=l<-1; b=l>1
        if g.sum()>2 and b.sum()>2: m=lambda p,r:D[np.ix_(p,r)][D[np.ix_(p,r)]>1e-6].mean(); print("  words A/B:",g.sum(),b.sum()," distance A-A",round(m(g,g),2),"B-B",round(m(b,b),2),"A-B",round(m(g,b),2))
        if q<2: panel(d,(60+q*1470,250,1470+q*1470,1500),flat(X),[x.replace("C","ch").replace("S","sh").replace("K","ckh").replace("T","cth") for x in n],["g" if z<-1 else "v" if z>1 else None for z in l],t,"",26)
    im.save("guides/blobs.png")
