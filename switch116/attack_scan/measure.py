"""refine traces, then measure each line. writes lines.pkl and check pictures"""
import sys; sys.path[:0]=["switch116","switch116/attack_scan"]
from trace import *
tr=pickle.load(open(D+"trace.pkl","rb")); out={}
for p in [q for q in pages if q[-1]=='r' and q!='f105r']:
    g,bg,c=load(p); m=np.clip(c-.08,0,.4); mb=body(m); H,Wd=g.shape; xs,Y,x0=tr[p]; n=Y.shape[1]
    X=np.arange(110,1290); C=np.array([np.interp(X,xs,Y[:,i]) for i in range(n)])
    S=nd.uniform_filter1d(nd.gaussian_filter1d(mb,2.5,axis=0),51,axis=1)
    Lf=np.full(n,X[0]);Rt=np.full(n,X[-1])
    Lm=np.zeros(n)
    for it in range(6):
        # extent of ink in the line
        K=np.array([[mb[int(y)-6:int(y)+7,x].max()>.07 if 10<y<H-10 else False for x,y in zip(X,C[i])] for i in range(n)]); K&=nd.uniform_filter1d(K.astype(float),31,axis=1)>.35
        N=nd.maximum_filter1d(K.astype(float),11,axis=1)
        for i in range(n):
            q=N[max(0,i-5):i+6].mean(0)>.62; q=nd.uniform_filter1d(q.astype(float),25,origin=-12)>.8; Lm[i]=X[q][0] if q.any() else np.nan
        Lm=nd.median_filter(Lm,7,mode="nearest")
        for i in range(n):
            w=X[K[i]&(X>=Lm[i]-22)]; g_=np.where(np.diff(w)>75)[0]; Lf[i],Rt[i]=w[0],(w[g_[0]] if len(g_) else w[-1])
        for i in range(n):
            a=X[(X>=Lf[i])&(X<=min(Rt[i],1240))][::10]; 
            if len(a)<8: continue
            r=8 if it<3 else 5; off=np.arange(-r,r+1); y0=np.interp(a,X,C[i]); v=np.array([[S[min(max(int(round(y+o)),0),H-1),x] for o in off] for x,y in zip(a,y0)])*np.exp(-.5*(off/7)**2)
            j=v.argmax(1); ok=(v.max(1)>.015)&(j>0)&(j<2*r); 
            if ok.sum()<8: continue
            t=(a-700)/500; o=np.round(y0)+off[j]; dg=min(3,1+ok.sum()//18); w=ok.astype(float)
            for _ in range(4): f=np.polyfit(t,o,dg,w=w+1e-6); res=o-np.polyval(f,t); w=ok/(1+(res/2)**2)
            tt=np.clip((X-700)/500,t[0]-.05,t[-1]+.05); C[i]=np.polyval(f,tt)
    # left edge past the star
    R=[]
    gr=np.hypot(nd.sobel(nd.gaussian_filter(c,.7),0),nd.sobel(nd.gaussian_filter(c,.7),1))/8
    tall=nd.binary_opening(c>.13,np.ones((13,1)))
    Lx=np.zeros(n)
    for i in range(n):
        x=np.arange(max(111,int(Lm[i]-22)),min(int(Lm[i]+90),1200)); col=np.array([c[int(round(C[i][a-110]))-6:int(round(C[i][a-110]))+7,a].max() for a in x])>.17
        run=nd.uniform_filter1d(col.astype(float),9)>.6; Lx[i]=x[run][0] if run.any() else np.nan
    words=P[p][0]
    for i in range(n):
        x=X[(X>=Lx[i])&(X<=Rt[i])] if Lx[i]==Lx[i] else X[(X>=Lm[i])&(X<=Rt[i])]; y=C[i][x-110]
        off=np.arange(-30,16); A=nd.map_coordinates(c,[y[None]+off[:,None],np.repeat(x[None],len(off),0)],order=1); Gm=nd.map_coordinates(gr,[y[None]+off[:,None],np.repeat(x[None],len(off),0)],order=1)
        b=A[24:37]                       # -6..+6 round the middle of the small letters
        cm=b.max(0); ink=cm>.15; dark=np.median(cm[ink]); 
        B=nd.map_coordinates(bg,[y,x],order=1); 
        mk=nd.binary_dilation(A>.5*dark,iterations=2)[24:37]; stroke=2*(b*mk).sum()/(Gm[24:37]*mk).sum()
        # small letters: separate blobs at half the line's own darkness
        lb,k=nd.label(A>.45*dark,np.ones((3,3))); hs=[]
        for s in nd.find_objects(lb):
            h=s[0].stop-s[0].start; w=s[1].stop-s[1].start; mid=(s[0].stop+s[0].start-1)/2-30
            if 6<=h<=15 and 5<=w<=45 and abs(mid)<=4: hs+= [h]*1
        T=A>.45*dark; T=nd.binary_opening(T,np.ones((12,1))); lb,k=nd.label(nd.binary_dilation(T,np.ones((1,9))),np.ones((3,3))); tops=[]
        for s in nd.find_objects(lb):
            top=30-s[0].start; bot=30-s[0].stop+1
            if 13<=top<=29 and bot<=6: tops.append(top)
        U=A[8:23]; 
        def sh(d): 
            k=np.tan(np.radians(d))*(np.arange(15)[::-1]); q=np.zeros(U.shape[1]+20)
            for r in range(15):
                z=np.interp(np.arange(len(q))-10+k[r],np.arange(U.shape[1]),np.clip(U[r],0,.5),0,0); q+=z
            return (np.diff(q)**2).sum()
        ds=np.arange(-30,46,1.5); e=[sh(d) for d in ds]; sl=ds[int(np.argmax(nd.gaussian_filter1d(e,1)))]
        ng=sum(len(w) for w in words[i]); lin=np.polyfit(x,y,1)
        l=x<x[0]+420; R.append(dict(y=y[l].mean(),left=Lx[i],right=Rt[i],slope=100*lin[0],slopeL=100*np.polyfit(x[l],y[l],1)[0],dark=dark,bg=np.median(B),stroke=stroke,body=np.mean(hs) if len(hs)>=4 else np.nan,nb=len(hs),tall=np.mean(sorted(tops)[len(tops)//4:]) if len(tops)>=3 else np.nan,slant=sl,adv=(x[-1]-x[0])/ng,wsp=1-ink.mean(),rough=np.nan))
    out[p]=dict(R=R,C=C,Lx=Lx,Rt=Rt,st=P[p][1]); print(p,n,"left nan",int(np.isnan(Lx).sum()),"min gap %.1f"%np.diff([r["y"] for r in R]).min(),flush=True)
    im=Image.open(f"data/raw/beinecke_half/{p}.jpg").convert("RGB"); d=ImageDraw.Draw(im)
    for i in range(n):
        if Lx[i]==Lx[i]:
            a=np.arange(int(Lx[i]),int(Rt[i]),6); d.line([(int(x),float(C[i][x-110])) for x in a],fill=(255,0,0) if i%5==0 else (0,90,255)); d.line([(Lx[i],R[i]["y"]-8),(Lx[i],R[i]["y"]+8)],fill=(0,160,0),width=2)
    im.save(D+f"ov_{p}.png")
pickle.dump(out,open(D+"lines.pkl","wb"))
