"""Own word crops and own whole-word measures (no letter cutting). Uses only the photo loader and the final box places from twohands. -> attack/words.npz"""
import sys; sys.path[:0]=["twohands","human/pen"]
from fit import *; from collections import Counter,defaultdict
MP=json.load(open("twohands/maps.json")); st={p:s["g"][0] for s in SH for p in s["pages"]}
cnt={g:Counter(b[0] for p in PG if st[p]==g for b in BX[p]) for g in "AB"}; WORDS=sorted(w for w in cnt["A"] if min(cnt["A"][w],cnt["B"][w])>=8)
Z=2; HW,HH=60,30     # half width / height of crop in photo px, at 2x
def crops(p,dy=0):
    d,pt,k=dark(load(D1+p+".jpg")); d=np.where(pt,0,np.maximum(d,0)); t=MP[p]["map"]; ti=math.atan2(t[4],t[1]); c,s=math.cos(ti),math.sin(ti); B=np.array([place(p,i,MP) for i in range(len(BX[p]))]); cx,cy=(B[:,0]+B[:,2])/2,(B[:,1]+B[:,3])/2; X0,Y0=c*cx+s*cy,-s*cx+c*cy; w=B[:,2]-B[:,0]; hb=B[:,3]-B[:,1]; base=Y0+hb/2; O=[]
    ln=[0]                                                # line number: x falls back = new line
    for i in range(1,len(B)): ln.append(ln[-1]+(X0[i]<X0[i-1]-20))
    ln=np.array(ln)
    for i,b in enumerate(BX[p]):
        if b[0] not in WORDS: continue
        ov=(X0-w/2<X0[i]+w[i]/2)&(X0+w/2>X0[i]-w[i]/2); dn=base[ov&(base>base[i]+12*t[5])]; up=base[ov&(base<base[i]-12*t[5])]
        yy,xx=np.mgrid[-HH*Z:HH*Z,-HW*Z:HW*Z]/Z; yy=yy+dy; own=np.abs(xx)<w[i]/2+4
        g=nd.map_coordinates(d,[cy[i]+s*xx+c*yy,cx[i]+c*xx-s*yy],order=1).astype(np.float32); q=ln==ln[i]; j=np.nonzero(q)[0]
        O.append((p,i,b[0],float(w[i]),float(hb[i]),float(dn.min()-base[i]) if len(dn) else np.nan,float(base[i]-up.max()) if len(up) else np.nan,int(i==j[0]),int(i==j[-1]),int(ln[i]),int(ln[-1]),g*own))
    return O
ORI=8
def measure(g,h,xh):
    """whole-word numbers. h = box height px, xh = page letter size px. Ink below the box and above it is wiped, so all words see the same frame"""
    s=nd.gaussian_filter(g,1.); mid=s.shape[0]//2; a,b=int(mid-h/2*Z-4),int(mid+h/2*Z+6); s=s.copy(); s[:max(a,0)]=0; s[b:]=0; pk=np.percentile(s[s>.12],85) if (s>.12).sum()>60 else 0
    if pk<.15: return None
    n=s/pk; m=n>.42; L,c=nd.label(m,np.ones((3,3)))
    if not c: return None
    sz=np.bincount(L.ravel()); k=sz>=40; k[0]=False
    for j,o in enumerate(nd.find_objects(L),1): k[j]&=o[0].stop>mid-h*Z*.15          # pieces lying wholly high = ink of the line above
    m=k[L]
    if m.sum()<150: return None
    n=np.where(nd.binary_dilation(m,iterations=2),n,0); X=np.nonzero(m.any(0))[0]; rows=m.sum(1).astype(float); w=np.ptp(X)+1; x=xh*Z
    e=nd.distance_transform_edt(m); r=(nd.maximum_filter(e,3)==e)&(e>1); stw=2*np.median(e[r]) if r.any() else np.nan
    # row with the writing line = strongest fall of ink under the thickest band
    q=nd.gaussian_filter1d(rows,2); top=q.argmax(); base=top+int(np.argmin(np.diff(q)[top:top+int(x)])) if top+3<len(q) else top; y=np.nonzero(m.any(1))[0]; tot=rows.sum()
    f=[w/x,stw/x,rows[:max(base-int(1.15*x),0)].sum()/tot,rows[base+3:].sum()/tot,(base-y[0])/x,m.sum()/(w*x),r.sum()/w]
    G=lambda o:nd.gaussian_filter(n,1.8,order=o); yy,xx,xy=G((2,0)),G((0,2)),G((1,1)); T=.5*np.arctan2(2*xy,xx-yy); l1=(xx+yy)/2-np.hypot((xx-yy)/2,xy); l2=(xx+yy)/2+np.hypot((xx-yy)/2,xy); up=np.degrees(np.arctan2(np.cos(T),-np.sin(T)))%180; v=m&(l1<-.01)&(abs(l2)<.6*abs(l1)); H=np.histogram(up[v],ORI,(0,180),weights=-l1[v])[0]; H=H/max(H.sum(),1e-6); f+=list(H)
    F=nd.label(~np.pad(m,1),)[0]; hs=np.bincount(F.ravel()); hs[0]=0; hs[F[0,0]]=0; f+=[math.sqrt(hs[hs>=12].sum())/x,(hs>=12).sum(),np.abs(np.diff(m.astype(int),axis=1)).sum()/2/len(y)]
    return f+[pk]
NAMES=["width","strokew","ink_high","ink_below","rise","fill","ridge"]+[f"dir{int((i+.5)*180/ORI)}" for i in range(ORI)]+["loop","loops","crossings"]
if __name__=="__main__":
    with ProcessPoolExecutor(6) as ex: A=[r for o in ex.map(crops,PG) for r in o]
    print(len(PG),"pages",len(WORDS),"words",len(A),"copies")
    # own page letter size: scale at which the page's words best fit the all-sheet mean picture of the same word; own check of the boxes at the same time
    im=np.array([r[-1] for r in A]); im=nd.gaussian_filter(im,(0,2,2))[:,::3,::3]; im/=np.sqrt((im**2).sum((1,2),keepdims=True))+1e-6; W=np.array([r[2] for r in A]); P=np.array([r[0] for r in A]); I=np.arange(len(A))
    T={w:im[W==w] for w in WORDS}; S={w:T[w].sum(0) for w in WORDS}; f=lambda a:np.fft.rfft2(a-a.mean())
    def best(a,t,sh=4): # peak correlation within +-6 px and where
        c=np.fft.irfft2(f(a)*np.conj(f(t)),a.shape); c=np.roll(c,(sh,sh),(0,1))[:2*sh+1,:2*sh+1]; j=np.unravel_index(c.argmax(),c.shape); return c.max()/np.sqrt(((a-a.mean())**2).sum()*((t-t.mean())**2).sum()),j[0]-sh,j[1]-sh
    big=[w for w in WORDS if len(T[w])>=40]; print("words used for the box check:",*big); g=np.random.default_rng(0); own=defaultdict(list); hit=defaultdict(list); dyx=defaultdict(list)
    for i in I:
        if W[i] not in big: continue
        c=[best(im[i],S[w]-(im[i] if w==W[i] else 0)) for w in big]; j=big.index(W[i]); hit[P[i]].append(np.mean([c[j][0]>c[q][0] for q in range(len(big)) if q!=j])); own[P[i]].append(c[j][0]); dyx[P[i]].append((c[j][1]*1.5,c[j][2]*1.5))
    B=sorted((np.mean(hit[p]),p,len(hit[p]),*np.median(dyx[p],0)) for p in hit); allh=[x for p in hit for x in hit[p]]
    print("right word beats the other words' pictures: mean share %.2f (0.5 = boxes on wrong words); A %.2f B %.2f"%(np.mean(allh),*[np.mean([x for p in hit if st[p]==g for x in hit[p]]) for g in "AB"])); print("weakest pages (share, page, words, shift y x px):",[(round(a,2),p,n,float(y),float(x)) for a,p,n,y,x in B[:14]]); print("pages with median shift over 3 px:",[(p,float(y),float(x),n) for a,p,n,y,x in B if max(abs(y),abs(x))>3])
    json.dump({p:[float(np.mean(hit[p])),len(hit[p]),*map(float,np.median(dyx[p],0))] for p in hit},open("twohands/attack/boxcheck.json","w"))
    xh={}
    for p in PG:                       # small-letter band: height over which row ink of the page's words stays above 45% of peak, tops aligned by box
        z=np.array([nd.gaussian_filter(r[-1],1).clip(0,1) for r in A if r[0]==p])
        if not len(z): continue
        v=[]
        for q in z: r=nd.gaussian_filter1d(q.sum(1),1.5); k=r.argmax(); u=np.nonzero(r[:k]<.45*r[k])[0]; d=np.nonzero(r[k:]<.45*r[k])[0]; (len(u) and len(d)) and v.append((k+d[0]-u[-1])/Z)
        xh[p]=np.median(v)
    F=[];K=[]
    for r in A:
        f1=measure(r[-1],r[4],xh[r[0]])
        if f1: F.append(f1); K.append(r[:-1])
    print("measured",len(F)); np.savez_compressed("twohands/attack/words.npz",F=np.array(F),page=[k[0] for k in K],box=[k[1] for k in K],word=[k[2] for k in K],meta=np.array([k[3:] for k in K],float),xhp=list(xh),xhv=list(xh.values()),names=NAMES+["dark"])
    if len(sys.argv)>1:
        for nm,ps in(("weak",[b[1] for b in B[:8]]),("rand",list(g.choice(PG,8,False)))):
            o=[]
            for p in ps: q=[r[-1] for r in A if r[0]==p][:7]; q+=[np.zeros_like(A[0][-1])]*(7-len(q)); o.append(np.hstack(q))
            Image.fromarray((255-255*np.clip(np.vstack(o)/.7,0,1)).astype(np.uint8)).save(sys.argv[1]+nm+".png")
