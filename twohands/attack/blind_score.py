"""Score the two blind sorters. Pile names were free, so the better of the two matchings is used and the p counts that choice."""
import json,csv,sys; import numpy as np; from math import comb; from PIL import Image; from scipy import ndimage as nd; from scipy.stats import spearmanr
sys.path[:0]=["twohands"]; from run import crowd
key=json.load(open("twohands/key.json")); SH={s["k"]:s for s in json.load(open("oneline/sheets.json"))}; S=[f"S{i:02d}" for i in range(1,22)]; sh=[key[s]["sheet"] for s in S]
y=np.array([SH[k]["g"][0]=="B" for k in sh]); assert all((key[s]["style"]=="B")==v for s,v in zip(S,y))
P1=np.array([int(s[1:]) in (5,6,7,10,11,14,15,16,17,19,20) for s in S]); P2=P1.copy(); P2[14]=False
n=21; auc=lambda x,l:(np.sign(x[l][:,None]-x[~l]).mean()+1)/2
def exact(p,l):
    """chance of at least this many matches, either naming, pile size and group size fixed"""
    b,k=int(l.sum()),int(p.sum()); m=lambda h:max(n-b-k+2*h,b+k-2*h); v=m(int((p&l).sum())); return v,sum(comb(b,h)*comb(n-b,k-h) for h in range(max(0,b+k-n),min(b,k)+1) if m(h)>=v)/comb(n,k)
for t,p in(("sorter 1",P1),("sorter 2",P2)): v,q=exact(p,y); print(t,f"match style {v}/21 exact p {q:.4f}; B sheets in B pile {(p&y).sum()}/6; A sheets in B pile {(p&~y).sum()}/15:",*[f"{s}={k}" for s,k,a,b in zip(S,sh,p,y) if a and not b],"; balanced",round(((p[y]).mean()+(~p[~y]).mean())/2,2))
v,q=exact(P1,P2); print("sorters agree",v,"/21 exact p",round(q,6),"kappa",round((v/n-(P1.mean()*P2.mean()+(1-P1.mean())*(1-P2.mean())))/(1-(P1.mean()*P2.mean()+(1-P1.mean())*(1-P2.mean()))),2))
print("scribe labels in B pile (sorter 2):",{h:f"{sum(P2[i] for i in range(n) if SH[sh[i]]['H']==h)}/{sum(SH[k]['H']==h for k in sh)}" for h in "1235"})
bk=np.array([k[0] for k in sh]); g=np.random.default_rng(1)
f=lambda p,b:np.mean([p[i]==p[j] for i in range(n) for j in range(i) if b[i]==b[j]]); v=f(P2,bk); z=[f(g.permutation(P2),bk) for _ in range(5000)]; print("booklet: pairs in one booklet put in same pile %.2f, shuffle mean %.2f p %.3f"%(v,np.mean(z),np.mean(np.array(z)>=v-1e-9)))
w=[]
for t in range(20000):
    q=P2.copy()
    for l in(y,~y): q[l]=g.permutation(q[l])
    w.append(f(q,bk))
print("   same, shuffled inside style: p %.3f; same-booklet pairs of different style %d, same pile %.2f"%(np.mean(np.array(w)>=v-1e-9),sum(bk[i]==bk[j] and y[i]!=y[j] for i in range(n) for j in range(i)),np.mean([P2[i]==P2[j] for i in range(n) for j in range(i) if bk[i]==bk[j] and y[i]!=y[j]])))
# cues
R=list(csv.DictReader(open("twohands/letters_half.csv",encoding="utf8"))); pg={}
for r in R: pg.setdefault(r["page"],{})[r["box"]]=[float(r[c]) for c in("xh","dark","stroke","sharp")]+[r["word"]]
C={}
def add(k,v): C.setdefault(k,[]).append(v)
for s,k in zip(S,sh):
    a=1-np.asarray(Image.open(f"twohands/blind/{s}.png"),float)/255; cells=[a[r*230:r*230+230,c*440:c*440+440] for r in(0,1) for c in range(3)]; m=[c>.35 for c in cells]
    add("image ink darkness",np.mean([c[q].mean() for c,q in zip(cells,m)])); add("image edge sharpness",np.mean([np.percentile(np.hypot(nd.sobel(c,0),nd.sobel(c,1))[q],90) for c,q in zip(cells,m)])); add("image stroke width",np.mean([2*q.sum()/max((q&~nd.binary_erosion(q)).sum(),1) for q in m]))
    add("image speckle (small bits)",np.mean([(np.bincount(nd.label(c>.15)[0].ravel())[1:]<25).sum() for c in cells])); add("image cut-off edge or stray top stroke",np.mean([q[:62].sum()/q.sum() for q in m[:4]]))
    add("image daiin width",np.mean([np.ptp(np.nonzero(q.any(0))[0]) for q in m[:4]])); add("image daiin height",np.mean([np.ptp(np.nonzero(q.any(1))[0]) for q in m[:4]]))
    pp=[p for p in SH[k]["pages"] if p in pg]; cp=[p for v in key[s]["copies"].values() for p,_ in v]; Q=np.array([[float(x) for x in v[:4]] for p in pp for v in pg[p].values()])
    for i,c in enumerate(("photo letter size","photo ink darkness","photo stroke","photo sharpness")): add(c,np.median(Q[:,i]))
    add("line spacing",np.mean([crowd(p) for p in cp])); add("supply of daiin+dy+dal",sum(v[4] in("daiin","dy","dal") for p in pp for v in pg[p].values())); add("pages the copies come from",len(set(cp))); add("page order",min(SH[k]["fol"]))
mean=(P1.astype(int)+P2)/2
print("\ncue: ranking of true style | of sorter-2 pile | inside A only: of pile (4 against 11), exact-ish shuffle p | leave-one-out single-cue sort matches style")
for k,v in C.items():
    v=np.array(v,float); A=~y; q=lambda x,l:max(auc(x,l),1-auc(x,l)); u=q(v[A],P2[A]); z=np.mean([q(v[A],g.permutation(P2[A]))>=u-1e-9 for _ in range(4000)]); srt=np.argsort(v); T=np.zeros(n,bool); T[srt[:10]]=True; print(f"  {k:40s} {q(v,y):.2f} | {q(v,P2):.2f} | {u:.2f} p {z:.3f} | lowest/highest 10 as a pile: {exact(T,y)[0]}/21, matches sorter 2 on {exact(T,P2)[0]}/21")
c=np.array(C["line spacing"]); print("\nline spacing (px) order:",*[f"{sh[i]}{'(B)' if y[i] else ''}{'*' if P2[i] else ''} {c[i]:.0f}" for i in np.argsort(c)],"  * = in sorter-2 B pile")
hi=set("D2 G2 E2 B1 C2 H1 Q2 E1 F1 G4 Q1 G3 F3".split()); hi2=set("D2 A4 H1 O1 B1 G2 G3 Q2 D4 G4 E2 E1 Q1 F3 F1".split()); print("\npiles against the original's style-not-told cut from run.txt, half 1 to 2 (13 sheets on the high side) and against the high side of half 2 to 1 (above 0):")
for t,p in(("sorter 1",P1),("sorter 2",P2)): print(" ",t,*[("%d/21 p %.4f"%exact(p,np.array([k in h for k in sh]))) for h in(hi,hi2)])
