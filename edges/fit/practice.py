"""Pour known texts into the Voynich's own page shapes. Kinds as in PROTOCOL.md. usage: practice.py scribe section runs"""
import sys,re,random,numpy as np
from voy import *; import score
from score import full,table,slack
CH={"C":"ch","S":"sh","T":"cth","K":"ckh","P":"cph","F":"cfh"}
def stream(name,nat,med,r):
    p={"selfcopy":"selfcopy_%d"%r.randint(1,2),"seam":"seam_ZL_23_%d"%r.randint(1,8),"latin":"latin_clean","italian":"italian_clean","naibbe":"naibbe"}[name]
    w=open(os.path.join(R,"recut/texts",p+".txt"),encoding="utf8").read().split(); k=r.randrange(len(w)); w=(w[k:]+w[:k])[:26000]
    if name in("selfcopy","seam","naibbe"):
        w=["".join(CH.get(c,c) for c in x) for x in w]; f=nat; W=[nat(x) for x in w]
    else:
        lw=dict(i=.55,l=.55,t=.7,r=.75,m=1.6,f=.7,j=.55); g=lambda x:sum(lw.get(c,1.) for c in x); W=np.array([g(x)+.6 for x in w]); s=44.4/W.mean(); W=list(np.maximum(8,W*s))
    return w,W
def shape(pages,med):
    """smooth edges and paragraph ends of the real pages"""
    O=[]
    for x in pages:
        L=x["lines"]; Rr=np.array([d["R"] if d["ok"] and not d["end"] and not d["draw"] else np.nan for d in L]); Ll=np.array([d["L"] if d["ok"] else np.nan for d in L]); n=len(L); E=[];S=[]
        for i in range(n):
            J=[j for j in range(max(0,i-5),min(n,i+6))]; q=Rr[J]; q=q[q==q]; E.append(np.median(q) if len(q)>=3 else np.nan); u=Ll[J]; u=u[u==u]; S.append(np.median(u) if len(u) else np.nan)
        if np.isnan(E).all(): continue
        O.append(dict(page=x["page"],sheet=x["sheet"],scale=x["scale"],E=np.array(E),S=np.array(S),lj=np.nan_to_num(Ll-np.array(S)),end=[d["end"] for d in L],draw=[d["draw"] or not d["ok"] for d in L]))
    return O
def pour(sh,txt,kind,med,gap,resid,r,edge_sd=6.,line_sd=.015,q=.25,first=.35):
    words,W=txt; k=0; out=[]; N=len(words); rn=r.gauss
    for pg in sh:
        LL=[]; prev=""; f=pg["scale"]; carry=None
        for i in range(len(pg["end"])):
            E,S=pg["E"][i],pg["S"][i]
            if E!=E or S!=S or E-S<2.5*med: LL.append(dict(L=np.nan,R=np.nan,C=0,W=0,W2=0,Wraw=0,Wbox=0,end=True,draw=True,ok=False,words=["?"])); continue
            S=S+pg["lj"][i]*(abs(pg["lj"][i])<med); ls=f*(1+rn(0,line_sd)); pos=S; nat=[]; dr=[]; ww=[]
            if kind==5: k=r.randrange(N-50)
            stop=False
            while len(nat)<40:
                if carry is not None: w,x,carry=carry[0],carry[1],None
                else: w,x=words[k%N],W[k%N]; k+=1
                raw=x
                fits=lambda x:pos+ls*x<=E+tol
                tol={1:rn(0,6),2:12+rn(0,8),3:12+rn(0,8),4:12+rn(0,8),5:0}[kind]
                if nat:
                    if kind==5:
                        if abs(pos+ls*x-E)>abs(E-pos): break
                    elif not fits(x):
                        if kind in(1,2): carry=(w,x); break
                        if kind==3:
                            room=(E+tol-pos)/ls
                            if r.random()<q and len(w)>=4 and room>.3*x:
                                c=min(len(w)-2,max(1,int(len(w)*min(.8,room/x)))); a=x*c/len(w); nat.append(a); d=max(3,ls*a+rn(0,resid)); dr.append(d); pos+=d+gap; ww.append(w[:c]); carry=(w[c:],x-a)
                            else: carry=(w,x)
                            break
                        if kind==4:
                            got=None
                            for _ in range(8):
                                j=max(0,k-1-r.randrange(1,60))
                                if fits(W[j]): got=j; break
                            if got is None or E+tol-pos<18: break
                            w,x=words[got],W[got]; raw=x; stop=E+tol-pos-ls*x<20
                else:
                    # habits of line starts: an added sign, and not the same first sign as the line above
                    same=w[0]==prev[:1]
                    if r.random()<(.75 if same else first*.8):
                        s=r.choice([c for c in "ydso" if c not in(prev[:1],w[0])]); w=s+w; x+=dict(y=9,d=9,s=7,o=8)[s]
                    prev=w; Wraw=raw
                nat.append(x); d=max(3,ls*x+rn(0,resid)); dr.append(d); pos+=d+max(0,gap+rn(0,2)); ww.append(w)
                if stop: break
            pos-=gap
            if r.random()<.2: nat[-1]+=5; pos+=5   # end sign
            over=pos-E
            Rr=E+(over if kind==1 else (.4*over if kind!=5 else .3*over))+rn(0,3 if kind==1 else edge_sd)
            g=lambda z:3*round(z/3)
            LL.append(dict(L=g(S),R=g(Rr+rn(0,2)),C=f*sum(nat)+gap*(len(nat)-1),W=f*nat[0],W2=f*nat[1] if len(nat)>1 else np.nan,Wraw=f*Wraw,Wbox=dr[0],end=pg["end"][i],draw=pg["draw"][i],ok=not pg["draw"][i],words=ww))
            if pg["end"][i]: carry=None
        out.append(dict(page=pg["page"],sheet=pg["sheet"],lines=LL))
    return out
def one(sh,name,kind,inf,r,seed,K=299,**kw):
    pg=pour(sh,stream(name,inf["nat"],inf["med"],r),kind,inf["med"],inf["gap"],inf["resid"],r,**kw); s=[x["sheet"] for x in pg]; T=table(pg,inf["med"]); o=full(T,s,K,seed)
    return o,[full(T,s,K,seed,w)["r"] for w in "PN"],full(table(pg,inf["med"],"Wraw"),s,K,seed)["r"],(T[:,2].std()*inf["med"],T[:,3].std()*inf["med"])
if __name__=="__main__":
    s,sec,n=sys.argv[1],None if sys.argv[2]=="-" else sys.argv[2],int(sys.argv[3]); o,inf=build("ZL",s,sec); sh=shape(o,inf["med"]); r=random.Random(7)
    print("shapes: scribe",s,sec,"runs per kind",n,"| r with luck p<.01 found; p10 = lowest tenth",flush=True)
    for kind in(1,2,3,4,5):
        Z=[]
        for i in range(n):
            nm=("selfcopy","seam","latin","italian")[i%4]; Z.append((nm,)+one(sh,nm,kind,inf,r,i))
        rr=np.array([z[1]["r"] for z in Z]); fd=np.array([z[1]["p"]<.01 for z in Z]); lo=np.array([z[1]["lo"]>0 for z in Z])
        print("kind",kind,"n %d"%Z[0][1]["n"],"M mean %.3f p10 %.3f p90 %.3f found %.0f%% (and sheet range above 0: %.0f%%)"%(rr.mean(),np.quantile(rr,.1),np.quantile(rr,.9),100*fd.mean(),100*(fd&lo).mean()),"| P %.3f N %.3f | added sign off %.3f | sd P %.1f N %.1f"%(*np.mean([z[2] for z in Z],0),np.mean([z[3] for z in Z]),*np.mean([z[4] for z in Z],0)),"| by text",{t:round(float(np.mean([z[1]["r"] for z in Z if z[0]==t])),3) for t in("selfcopy","seam","latin","italian")},flush=True)
