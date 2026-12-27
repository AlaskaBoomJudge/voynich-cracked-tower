"""Cut the shared words into letters and measure each letter. Style and page name are never used here. -> twohands/letters_half.csv, letters_full.csv (same photos at full size, as a check)"""
import sys; sys.path[:0]=["twohands","human/pen"]
from fit import *; from collections import Counter,defaultdict
M=json.load(open("twohands/maps.json")) if os.path.exists("twohands/maps.json") else {}; Z=3; HR={r["page"]:r["file"] for r in json.load(open("sheet_survey/highres.json"))}
st={p:s["g"][0] for s in SH for p in s["pages"]}; cnt={g:Counter(b[0] for p in PG if st[p]==g for b in BX[p]) for g in "AB"}; WORDS=sorted(w for w in cnt["A"] if min(cnt["A"][w],cnt["B"][w])>=8)
MX,MT,MB=5,7,11      # margins round the box, photo px
UN=re.compile(r"c[tkpf]h|ch|sh|."); WD=dict(ch=1.5,sh=1.5,ckh=2.3,cth=2.3,k=1.5,t=1.5,p=1.6,f=1.6,i=.5,e=.6,n=.9,m=1.3,l=1.,q=.9,a=.95,o=.8,d=.8,y=.85,r=.8,s=.8); U={w:UN.findall(w) for w in WORDS}
def crops(p,src,words):
    """darkness of each wanted word at 3x the 1400-wide photo, straightened, stray ink cut off"""
    a=load(D1+p+".jpg" if src=="half" else HR[p]); d,pt,k=dark(a); d=np.where(pt,0,d); t=M[p]["map"]; ti=math.atan2(t[4],t[1]); out=[]
    for i,b in enumerate(BX[p]):
        if b[0] not in words: continue
        x0,y0,x1,y1=place(p,i,M); cx,cy=(x0+x1)/2,(y0+y1)/2; w,h=x1-x0+2*MX,y1-y0+MT+MB; yy,xx=np.mgrid[0:int(h*Z),0:int(w*Z)]/Z; X,Y=xx-w/2,yy-MT-(y1-y0)/2; c,s=math.cos(ti),math.sin(ti); g=nd.map_coordinates(d,[(cy+s*X+c*Y)*k,(cx+c*X-s*Y)*k],order=1,mode="nearest").astype(np.float32); out.append((i,b[0],g))
    return out,k,math.degrees(ti),a
def clean(g):
    """-> darkness over the ink's own local peak, ink mask, peak; None if a hole, blot or missing ink spoils the word"""
    s=nd.gaussian_filter(g,1.2); H,W=s.shape; T,B,E=MT*Z,H-MB*Z,MX*Z; core=s[T:B,E:W-E]; pk=np.percentile(core[core>.12],85) if (core>.12).sum()>60 else 0
    if pk<.15: return None
    lp=np.clip(nd.gaussian_filter(nd.maximum_filter(np.minimum(s,1.3*pk),25),6),.65*pk,1.3*pk); n=s/lp; m=n>.42; L,c=nd.label(m,np.ones((3,3)))
    for j,o in enumerate(nd.find_objects(L),1):
        q=L[o]==j; ar=q.sum(); y=np.arange(o[0].start,o[0].stop); x=np.arange(o[1].start,o[1].stop); inn=q[(y>=T-6)&(y<B+3)][:,(x>=E-6)&(x<W-E+6)].sum()/ar
        if ar<60 or inn<.55 or s[o][q].max()<.5*pk: m[o][q]=False; n[o][q]=0
        elif o[0].start<=3: k=q[:T-6-o[0].start] if T-6>o[0].start else q[:0]; m[o][:len(k)][k]=False
        if m[o][q].any() and o[0].stop==H: k=max(0,B+6-o[0].start); m[o][k:][q[k:]]=False
    L,c=nd.label(m,np.ones((3,3))); O=nd.find_objects(L); low=T+.5*(B-T); up=[j for j,o in enumerate(O,1) if o[0].stop<low]      # pieces that do not reach the writing line: kept only if small and close
    if up:
        far=nd.distance_transform_edt(~(m&~np.isin(L,up)))
        for j in up:
            q=L==j
            if q.sum()>500 or far[q].min()>9: m[q]=False; n[q]=0
    if m.sum()<150: return None
    x=np.nonzero(m.any(0))[0]; e=nd.distance_transform_edt(m); mx=(nd.maximum_filter(e,5)==e)&(e>1); st=np.median(e[mx]) if mx.any() else 9
    return None if np.ptp(x)<.8*(W-2*E) or e.max()>3.2*st or x.size<.75*np.ptp(x)-.25*W else (n,m,pk)
def cut(m,u,wd):
    """letter borders: thin places near where the letter widths say"""
    x=np.nonzero(m.any(0))[0]; a,b=x[0],x[-1]+1; N=len(u)
    if N==1: return [a,b]
    P=nd.gaussian_filter1d(m[int(np.nonzero(m.any(1))[0][0]):].sum(0).astype(float),1.); P=P/max(P[a:b].mean(),1); e=a+(b-a)*np.cumsum(wd)/np.sum(wd); q=(b-a)/np.sum(wd); X=np.arange(a,b); best=None
    for j in range(N-1):
        c=P[a:b]+9*((X-e[j])/q)**2
        if j==0: S=np.where(X-a<.6*q*wd[0],1e9,c); T=[]
        else:
            mn=np.full(b-a,1e9); ar=np.zeros(b-a,int); gap=max(4,int(.6*q*wd[j])); r=(1e9,0)
            for i in range(b-a):
                if i>=gap and S[i-gap]<r[0]: r=(S[i-gap],i-gap)
                mn[i],ar[i]=r
            S=mn+c; T.append(ar)
    S=np.where(b-X<.6*q*wd[-1],1e9,S); i=int(S.argmin()); o=[i]
    for ar in T[::-1]: i=ar[i]; o.append(i)
    return [a]+[a+int(v) for v in o[::-1]]+[b]
def main(q,l):
    """the letter itself: largest piece in its slot plus pieces almost touching it"""
    L,c=nd.label(q,np.ones((3,3)))
    if c<2: return q
    s=np.bincount(L.ravel()); s[0]=0; y=nd.maximum_position(np.broadcast_to(np.arange(q.shape[0])[:,None],q.shape),L,range(1,c+1)); w=s[1:]*np.array([1 if a[0]>.5*q.shape[0] else .3 for a in y]); j=1+int(np.argmax(w)); f=nd.distance_transform_edt(L!=j); g=9 if l in("n","r","s","k","t","sh","m") else 4
    return np.isin(L,[i for i in range(1,c+1) if i==j or f[L==i].min()<=g])
def hole(n,m):
    """largest closed white spot at middle threshold (px) and the strength of its weakest wall (0 open to 1)"""
    def big(t):
        z=np.pad(n<t,1,constant_values=True); L,c=nd.label(z)
        if c<2: return 0,None
        s=np.bincount(L.ravel()); s[0]=0; s[L[0,0]]=0; j=s.argmax(); return s[j],(L==j)[1:-1,1:-1]
    a=big(.42)[0]; cl=0.
    for t in np.arange(.15,1.,.05):
        if big(t)[0]>=12: cl=t
    return float(a),cl
def ang(m,n,lo,hi):
    """mean direction of strokes with angle from upright in [lo,hi], degrees, right lean = plus"""
    G=lambda o:nd.gaussian_filter(n,2.,order=o); yy,xx,xy=G((2,0)),G((0,2)),G((1,1)); t=.5*np.arctan2(2*xy,xx-yy); l1=(xx+yy)/2-np.hypot((xx-yy)/2,xy); l2=(xx+yy)/2+np.hypot((xx-yy)/2,xy)
    nx,ny=-np.sin(t),np.cos(t); up=(np.degrees(np.arctan2(ny,nx))+90)%180-90; q=m&(l1<-.01)&(abs(l2)<.5*abs(l1))&(up>=lo)&(up<=hi); return (float(np.average(up[q],weights=-l1[q])),int(q.sum())) if q.sum()>=25 else (np.nan,0)
def measure(n,m,u,c,xh):
    """one row per letter: dict name->value, sizes over the page's small-letter height"""
    R=[]
    for j,l in enumerate(u):
        z=main(m[:,c[j]:c[j+1]],l); v=np.where(z|~m[:,c[j]:c[j+1]],n[:,c[j]:c[j+1]],0); ys=np.nonzero(z.any(1))[0]; xs=np.nonzero(z.any(0))[0]
        if z.sum()<30: R.append((j,l,{})); continue
        t,b=ys[0],ys[-1]+1; w,h=xs[-1]-xs[0]+1,b-t; f={}; q=z.astype(bool); qq=np.where(q,1,0)
        if l in ("a","o"): f.update(wh=w/h)
        if l in ("d","y","l","r","s","n"): f.update(wh=w/h,tall=h/xh)
        if l in ("k","t"): f["tall"]=h/xh; f["wh"]=w/h
        if l in "aody" and len(l)==1: a,k=hole(v[max(t-3,0):b+3],q); f["closed"]=k; f["loop"]=math.sqrt(a)/xh
        if l in ("k","t"): a,k=hole(v[max(t-3,0):b+3],q); f["loop"]=math.sqrt(a)/xh
        if l=="y":
            r=q[t+int(.62*h):b]; x=np.nonzero(r.any(0))[0]; top=np.nonzero(q[t:t+int(.5*h)].any(0))[0]
            if len(x) and len(top): f["tail_left"]=(top[0]-x[0])/xh; low=np.nonzero(q[b-max(3,h//10):b])[1]; f["tail_curl"]=(low.mean()-x[0])/xh
        if l=="n":
            top=q[t:t+int(.4*h)]; x=np.nonzero(top.any(0))[0]
            if len(x): f["tail_back"]=(xs[-1]-x[0])/xh
        if l in ("r","s"):
            Y,X=np.nonzero(q); u1=Y<t+.35*h; lo1=Y>=t+.6*h
            if u1.any() and lo1.any(): f["plume"]=math.degrees(math.atan2(X[u1].mean()-X[lo1].mean(),Y[lo1].mean()-Y[u1].mean())); f["plume_reach"]=(X[u1].max()-X[lo1].max())/xh
        if l in ("i","n","a","d","k","t","ch","sh","l"): s=ang(q,v,-38,38); f["lean"]=s[0]
        R.append((j,l,f))
    return R
def one(job):
    p,src=job; W,k,ti,a=crops(p,src,set(WORDS)); O=[]
    for i,w,g in W:
        c=clean(g)
        if c: O.append((i,w)+c)
    return p,ti,O
def gaps(m,c,xh):
    """white between neighbors in the small-letter band, on average, over small-letter height"""
    y=np.nonzero(m.any(1))[0]; o=[]
    for x in c[1:-1]:
        r=m[:,max(c[0],x-int(.6*xh)):x+int(.6*xh)]; mid=min(x-c[0],int(.6*xh)); w=[]
        for row in r[y[0]:y[-1]+1]:
            L=np.nonzero(row[:mid])[0]; R=np.nonzero(row[mid:])[0]
            if len(L) and len(R): w.append(mid-L[-1]-1+R[0])
        o.append(np.percentile(w,20)/xh if len(w)>8 else np.nan)
    return o
def run(src):
    with ProcessPoolExecutor(6) as ex: A=list(ex.map(one,[(p,src) for p in PG]))
    wd={w:np.array([WD.get(l,1.) for l in U[w]]) for w in WORDS}; al=[(p,ti,*r) for p,ti,O in A for r in O]
    W0={w:v/v.sum() for w,v in wd.items()}
    for it in range(3):
        cuts=[cut(r[5],U[r[3]],wd[r[3]]) for r in al]; g=defaultdict(list)
        for r,c in zip(al,cuts): g[r[3]].append(np.diff(c)/(c[-1]-c[0]))
        wd={w:.5*np.median(g[w],0)+.5*W0[w] if w in g else wd[w] for w in WORDS}           # word's own widths, all sheets pooled
    H=defaultdict(list)
    for r,c in zip(al,cuts):
        for j,l in enumerate(U[r[3]]):
            if l in("a","o"): y=np.nonzero(main(r[5][:,c[j]:c[j+1]],l).any(1))[0]; len(y) and H[r[0],l].append(np.ptp(y)+1)
    allh=np.median([v for h in H.values() for v in h]); xh={p:float(np.mean([np.median(H[p,l]) if len(H[p,l])>=3 else allh for l in "ao"])) for p in PG}
    rows=[]
    for r,c in zip(al,cuts):
        p,ti,i,w,n,m,pk=r; e=nd.distance_transform_edt(m); mx=(nd.maximum_filter(e,5)==e)&(e>1); base=dict(page=p,box=i,word=w,xh=round(xh[p],2),tilt=round(ti,2),dark=round(float(pk),3),stroke=round(2*float(np.median(e[mx])),2) if mx.any() else np.nan,sharp=round(float(np.percentile(np.hypot(nd.sobel(n,0),nd.sobel(n,1)),97)),3)); x=c[-1]-c[0]
        F=[("w"+str(j)+l,l+"_"+k,v) for j,l,f in measure(n,m,U[w],c,xh[p]) for k,v in f.items()]
        F+= [("g"+str(j),"gap",v) for j,v in enumerate(gaps(m,c,xh[p]))]
        if len(U[w])>1: F.append(("all","word_width",x/xh[p]))
        rows+=[dict(base,place=a,measure=b,value=round(float(v),4)) for a,b,v in F if v==v]
    with open(f"twohands/letters_{src}.csv","w",newline="",encoding="utf8") as f: w=csv.DictWriter(f,list(rows[0])); w.writeheader(); w.writerows(rows)
    print(src,len(al),"words cut of",sum(b[0] in WORDS for p in PG for b in BX[p]),"; rows",len(rows),"; small-letter height px (1400 frame)",round(allh/Z,1)); return al,cuts,xh
if __name__=="__main__":
    print(len(WORDS),"shared words:",*WORDS); al,cuts,xh=run("half")
    if "--view" in sys.argv:
        g=np.random.default_rng(5); T=[]
        for w in ("daiin","dar","dy","ol","dal","or","chol","chey","okaiin","oky","aiin","shy","chody","s"):
            I=[i for i,r in enumerate(al) if r[3]==w]; row=np.full((130,1540),255,np.uint8); x=0
            for i in g.permutation(I)[:9]:
                r=al[i]; z=(255*(1-np.clip(r[4],0,1.2)/1.2)).astype(np.uint8); z=np.where(r[5],z,(z//2+127)); h,wd=z.shape; h=min(h,130)
                for c in cuts[i]: z[:,min(c,wd-1)]=0
                if x+wd>1540: break
                row[:h,x:x+wd]=z[:h]; x+=wd+12
            T.append(row)
        Image.fromarray(np.vstack(T)).save(sys.argv[-1])
    run("full")
