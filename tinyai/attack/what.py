"""How much of the map is a chain, word counts, word length? Seed-to-seed, short words."""
from common import *; import pickle
B,CH,WF,WS=pickle.load(open("tinyai/attack/base.pkl","rb"))
rows=[]
for n,s,W in P:
    for q,(i,j,w,a,e) in enumerate(W): rows.append((n,i,j,w,B[n][a:e].mean(),*[CH[o][n][a:e].mean() for o in(1,2,3,4)],WF[n][q],WS[n][q],s[e-1]==" ",B[n][a:e].sum(),CH[2][n][a:e].sum()))
A=lambda k:np.array([r[k] for r in rows]); ai=A(4); ln=np.array([len(r[3]) for r in rows]); wf=A(9).astype(float); ws=A(10).astype(float); sec=np.array([meta[r[0]]["I"] for r in rows]); L=np.array([meta[r[0]].get("L") or "U" for r in rows])
pickle.dump((rows,ln),open("tinyai/attack/rows.pkl","wb"))
print("rank link, word color with: chain1..4",[round(sp(ai,A(k)),3) for k in(5,6,7,8)],"word count in training",round(sp(ai,-wf),3),"same style",round(sp(ai,-ws),3),"word length",round(sp(ai,ln),3))
print("straight-line link with chain 1-4",[round(pe(ai,A(k)),3) for k in(5,6,7,8)])
X=np.c_[np.ones(len(ai)),A(6),A(7),A(8),np.log2(wf+1),np.log2(ws+1),*[(ln==k) for k in range(1,9)],*[(sec==k) for k in set(sec)]].astype(float)
def ex(X,y): return 1-(y-X@np.linalg.lstsq(X,y,rcond=None)[0]).var()/y.var()
print("explained: chain3 only",round(ex(X[:,[0,2]],ai),3),"chains",round(ex(X[:,:4],ai),3),"word counts",round(ex(X[:,[0,4,5]],ai),3),"chains+counts",round(ex(X[:,:6],ai),3),"+length+section",round(ex(X,ai),3))
pg=np.array([r[0] for r in rows]); big=[n for n in ORDER if (pg==n).sum()>=40]; m=lambda v:np.array([v[pg==n].mean() for n in big])
print("page averages: AI with chain2, chain3",round(sp(m(ai),m(A(6))),3),round(sp(m(ai),m(A(7))),3),"with share of unknown words",round(sp(m(ai),m(wf==0)),3)," within page, words, chain3",round(np.mean([sp(ai[pg==n],A(7)[pg==n]) for n in big]),3))
k=lambda v:{n for n in np.array(range(len(v)))[v>=np.quantile(v,.95)]}
print("top 5% shared with chain2/3",round(len(k(ai)&k(A(6)))/len(k(ai)),2),round(len(k(ai)&k(A(7)))/len(k(ai)),2))
print("gain over chain2, bits per sign, by times the word is in training:",{str(a):(round((A(12)[q].sum()-A(4+7+1-1+0)[q].sum())/ (ln[q]+1).sum(),3) if False else round((A(13)[q].sum()-A(12)[q].sum())/(ln[q]+1).sum(),3),int(q.sum())) for a in((0,0),(1,3),(4,20),(21,9999)) for q in[(wf>=a[0])&(wf<=a[1])]})
lo,hi=np.quantile(ai,[.05,.97]); print("\ncolor scale",round(lo,2),round(hi,2)," length: words, mean per sign, share darkest(97%), share in top 5%, total bits; chain2 per sign")
for l in range(1,11):
    q=ln==l if l<10 else ln>=10; print("  ",l,q.sum(),ai[q].mean().round(2),f"{100*(ai[q]>=hi).mean():.0f}%",f"{100*(ai[q]>=np.quantile(ai,.95)).mean():.0f}%",A(12)[q].mean().round(1),A(6)[q].mean().round(2),"seen 20+ times in training:",f"{100*(wf[q]>=20).mean():.0f}%")
z=ai>=hi; print("words of 1-2 signs:",(ln<=2).mean().round(3),"of all,",(ln[z]<=2).mean().round(3),"of the darkest")
print("darkest words that are common (20+ in training):",(wf[z]>=20).mean().round(3),Counter(un(r[3]) for r,a in zip(rows,z&(wf>=20)) if a).most_common(12))
# seeds, whole words not at line end; npz with ends separate
off={}
def words(z,n,W,s): return [z[n][a:e].mean() for i,j,w,a,e in W if s[e-1]==" "]
import glob
for k in range(8):
    N=[(n,s,W) for n,s,W in P if f[n]==k]; base=np.load(f"tinyai/gpu/f{k}_s1.npz"); a=np.concatenate([words(base,n,W,s) for n,s,W in N]); an=np.array([words(base,n,W,s).__len__() for n,s,W in N]); 
    for g in sorted(glob.glob(f"tinyai/gpu/f{k}_s*.npz")+glob.glob(f"tinyai/gpu/bake_*_{k}.npz")+glob.glob(f"tinyai/gpu/ctx_zl_384_{k}.npz")+glob.glob(f"tinyai/gpu/f{k}_told_s*.npz")):
        try: z=np.load(g); b=np.concatenate([words(z,n,W,s) for n,s,W in N])
        except Exception as x: continue
        d=b-b.mean()-(a-a.mean()); c=np.cumsum(np.r_[0,an]); pm=lambda v:[v[c[i]:c[i+1]].mean() for i in range(len(an)) if an[i]>=30]; t=lambda v:v>=np.quantile(v,.95); print("  group",k,g.split("\\")[-1].split("/")[-1],"words",round(pe(a,b),3),"top 5% shared",round((t(a)&t(b)).sum()/t(a).sum(),2),"pages",round(sp(pm(a),pm(b)),3),"typical change",round(np.std(d),2),"of spread",round(a.std(),2))
