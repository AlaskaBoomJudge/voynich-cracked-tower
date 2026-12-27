"""Page angles from both rulers, with how well two halves of a page's words agree. Looks at no sheet information."""
import sys; sys.path[:0]=["human/attack_sheet_ruler"]
from ruler import *
def peak(H): h=H.sum(0); h=h/np.maximum(h.sum(1,keepdims=True),1e-9); v=-np.array([np.convolve(x,np.ones(6),"valid").max() for x in h]); z=(v*np.exp(2j*np.radians(TH))).mean(); return (math.degrees(np.angle(-z))/2)%180,2*abs(z)/-v.mean()
CL=lambda w:0 if re.search("[iI]",w) else 1 if re.search("ed|ee",w) else 2 if re.search("[tkpf]",w) else 3
gap=lambda a,b:(a-b+90)%180-90
if __name__=="__main__":
    R={}; r=np.random.default_rng(0)
    for f in sorted(os.listdir(O)):
        p=f[:-4]; q=np.load(O+f); H,th,W,wd,tl=q["H"],q["eth"],q["ew"],q["ewd"],float(q["tilt"]); nw=len(H); c=np.array([CL(w[0]) for w in BX[p]]); has=np.flatnonzero(H.sum((1,2))>0); half=np.zeros(nw,int); half[has[r.permutation(len(has))]]=np.arange(len(has))%2
        e=edge_angle(th,W,tl); k=peak(H)
        if e is None: continue
        ea=lambda m:(lambda z:z and z[0])(edge_angle(th[m],W[m],tl)); ca=lambda m:float((peak(H[m])[0]-tl)%180) if m.sum()>4 else None
        R[p]=dict(words=len(has),tilt=tl,dk=float(q["dk"]),edge=e[0],edge_s=e[1],w=e[2],chord=(k[0]-tl)%180,chord_s=k[1],eh=[ea(half[wd]==i) for i in (0,1)],ch=[ca(half==i) for i in (0,1)],ec=[ea(c[wd]==i) for i in range(4)],cc=[ca(c==i) for i in range(4)],mix=[float((c[has]==i).mean()) for i in range(4)],width=float(np.median(W)),upl=[(lambda u,l:float(np.log(np.median(W[u])/np.median(W[l]))) if u.sum()>30 and l.sum()>30 else None)((c[wd]==i)&(np.abs(gap(th-tl,90))<20),(c[wd]==i)&(np.abs(gap(th-tl,0))<20)) for i in range(4)])
    json.dump(R,open("human/attack_sheet_ruler/pages.json","w")); print(len(R),"pages")
    for n,s,h in (("edge","edge_s","eh"),("chord","chord_s","ch")):
        P=list(R); d=np.array([abs(gap(*R[p][h])) if None not in R[p][h] else np.nan for p in P]); st=np.array([R[p][s] for p in P]); w=np.array([R[p]["words"] for p in P]); a=np.array([R[p][n] for p in P])
        print(n,"angle quantiles",np.round(np.percentile(a,[2,10,25,50,75,90,98]),1),"strength",np.round(np.percentile(st,[5,25,50,75]),2))
        for lo,hi in zip(np.percentile(st,[0,10,25,50,75]),np.percentile(st,[10,25,50,75,100])): g=(st>=lo)&(st<=hi); print(f"   strength {lo:.2f}-{hi:.2f}: halves differ by {np.nanmedian(d[g]):.1f} (median) {np.nanmean(d[g]):.1f} (mean)")
        for lo,hi in ((0,40),(40,80),(80,150),(150,999)): g=(w>=lo)&(w<hi); print(f"   words {lo}-{hi}: {g.sum()} pages, halves differ by {np.nanmedian(d[g]):.1f} {np.nanmean(d[g]):.1f}")
