import pickle,numpy as np
D="switch116/attack_scan/"; O=pickle.load(open(D+"lines.pkl","rb"))
M=["left","slope","slopeL","dark","bg","stroke","body","tall","slant","adv"]
def col(p,m): return np.array([r[m] for r in O[p]["R"]],float)
print("== line gaps (middle of small letters to middle, first 420 px of the lines)")
allp=[]
for p in O:
    y=col(p,"y"); g=np.diff(y); st=np.array(O[p]["st"][1:],bool); w=np.median(g[~st]); r=g/w; allp+=[(round(float(x),2),p,i+1) for i,x in enumerate(r) if st[i]]
    print(p,"lines",len(y),"usual gap %.1f px"%w,"spread %.1f"%(1.48*np.median(abs(g[~st]-w))),"| paragraph gaps, median %.1f, all as ratio"%np.median(g[st]),np.round(r[st],2),"| largest gap ratio %.2f after line %d"%(r.max(),r.argmax()+1))
y=col("f116r","y"); g=np.diff(y); print("f116r all gaps",np.round(g,1)); print("gap 30/31 %.1f; median of lines 20-30 %.1f, of 31-45 %.1f, 46-50 %.1f"%(g[29],np.median(g[19:29]),np.median(g[30:44]),np.median(g[45:])))
allp.sort(reverse=True); print("largest paragraph gaps, all pages (n=%d)"%len(allp),allp[:12])
sp=np.diff(col("f116r","y")); 
def stepfit(v,y,c,deg=2,win=None):
    n=len(v); i=np.arange(n); ok=np.isfinite(v)
    if win: ok&=(i>=c-win)&(i<c+win)
    if ok[:c].sum()<6 or ok[c:].sum()<6: return np.nan,np.nan
    t=(y-y.mean())/y.std(); X=np.column_stack([t**k for k in range(deg+1)]+[(i>=c)*1.])[ok]; z=v[ok].copy(); w=np.ones(len(z))
    for _ in range(8):                      # robust (Huber)
        b=np.linalg.lstsq(X*w[:,None]**.5,z*w**.5,rcond=None)[0]; r=z-X@b; s=1.48*np.median(abs(r))+1e-9; w=np.minimum(1,1.5*s/np.maximum(abs(r),1e-9))
    s2=(w*r*r).sum()/(len(z)-X.shape[1]); return b[-1],b[-1]/np.sqrt(s2*np.linalg.inv((X*w[:,None]).T@X)[-1,-1])
print("\n== step at 30/31 on top of a smooth bend down the page")
print("measure | mean above, below | ten lines before, ten after | step (t) over a quadratic | over a line | in +-10 lines, straight trend | place of |t| among f116r cuts | share of cuts on other pages with |t| as large | other pages at matching height: t")
yc=(y[29]+y[30])/2; hf=30/50
res={}
for m in M+["gap"]:
    get=lambda p:(np.r_[np.diff(col(p,"y")),np.nan] if m=="gap" else col(p,m))
    v=get("f116r").copy(); 
    if m=="gap": v[29]=np.nan
    s,t=stepfit(v,y,30); s1,t1=stepfit(v,y,30,1); s3,t3=stepfit(v,y,30,1,10)
    own=[abs(stepfit(v,y,c)[1]) for c in range(8,43)]; oth={}; mt=[]; pk={}
    for p in O:
        if p=="f116r": continue
        q=get(p); yy=col(p,"y"); cs=range(8,len(q)-7); tt=np.array([stepfit(q,yy,c)[1] for c in cs]); oth[p]=tt
        k=int(np.argmin([abs(yy[c]-yc) for c in cs])); 
        stt=[c for c in cs if O[p]["st"][c]]; 
        if stt: k=min(range(len(cs)),key=lambda j:(not O[p]["st"][cs[j]],abs(yy[cs[j]]-yc)))
        mt.append(round(float(tt[k]),1)); pk[p]=(cs[int(np.nanargmax(abs(tt)))],round(float(tt[np.nanargmax(abs(tt))]),1))
    o=np.concatenate(list(oth.values())); o=o[np.isfinite(o)]
    print(f"{m:7s}| {np.nanmean(v[:30]):.3g}, {np.nanmean(v[30:]):.3g} | {np.nanmean(v[20:30]):.3g}, {np.nanmean(v[30:40]):.3g} | {s:+.3g} ({t:+.1f}) | {s1:+.3g} ({t1:+.1f}) | {s3:+.3g} ({t3:+.1f}) | {1+sum(a>abs(t) for a in own)} of {len(own)} (max {np.nanmax(own):.1f} after {8+int(np.nanargmax(own))}) | {np.mean(abs(o)>=abs(t)):.2f} | {mt} ")
    res[m]=pk
print("\nlargest step on each other page (cut after line, t)"); 
for m,pk in res.items(): print(m,pk)
