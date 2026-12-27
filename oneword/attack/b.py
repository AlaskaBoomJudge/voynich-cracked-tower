"""b.py VERSION : is the odd one out inside its line more than line likeness alone makes? Null: words swapped inside page x place x length, but the lines are kept as alike as the real ones (Metropolis, strength tuned)"""
import sys,os; sys.path[:0]=["oneword/attack"]; from a import *
import math,random
ver=sys.argv[1]; NS=int(sys.argv[2]); L=text(ver); c=cells(L); nl=len(c["u"]); li=c["li"]; nc=np.bincount(li); st=np.cumsum(nc)-nc; g=np.unique(c["pg"]*400+c["j"]*20+c["ln"],return_inverse=True)[1]; W0=c["W"]; voc=sorted(set(W0)); ix={w:i for i,w in enumerate(voc)}; ids=np.array([ix[w] for w in W0])
fn=f"oneword/attack/sim_{ver}.npy"
B=sorted({b for w in voc for b in zip("^"+w,w+"$")}); bi={b:i for i,b in enumerate(B)}; Q=np.zeros((len(voc),len(B)),np.int8)
for i,w in enumerate(voc):
    for b in zip("^"+w,w+"$"): Q[i,bi[b]]+=1
ln=np.array([len(w)+1 for w in voc],float); V=len(voc); M=np.zeros((V,V),np.float32)
for m in range(1,Q.max()+1): q=sp.csr_matrix((Q>=m).astype(np.float32)); M+=(q@q.T).toarray()
M*=2; M/=(ln[:,None]+ln[None]); assert abs(M[3,50]-sim(voc[3],voc[50]))<1e-5
grp=[np.where(g==k)[0] for k in range(g.max()+1)]; mates=[grp[k].tolist() for k in g]; free=[t for t in range(len(g)) if len(mates[t])>1]
def U(x):   # likeness to line mates (mean), and like-pairs table of each line
    z=np.zeros(len(x))
    for a in range(nl): s=slice(st[a],st[a]+nc[a]); m=M[np.ix_(x[s],x[s])]; z[s]=(m.sum(1)-np.diag(m))/(nc[a]-1)
    return z
def stats(x):
    z=-U(x); r=[]; o=np.lexsort((-z,li)); y=z[o]; f=st; e=st+nc-1; big=nc>=5; mean=np.bincount(li,z)/nc; sd=np.sqrt(np.bincount(li,(z-mean[li])**2)/nc)+1e-9
    return np.array([z.mean(),(y[f]-y[f+1])[big].mean(),(y[f+1]-y[f+2])[big].mean(),(y[e-1]-y[e])[big].mean(),((y[f]-mean))[big].mean(),((mean-y[e]))[big].mean(),((y[f]-y[f+1])/sd)[big].mean(),((y[f]-y[f+1])/sd>1)[big].mean(),sd[big].mean()])
SN=["mean unlikeness","gap 1st-2nd odd","gap 2nd-3rd odd","gap at the most typical end","oddest minus mean","mean minus most typical","gap 1st-2nd in line spreads","lines with a clear odd one (gap over 1 spread)","spread"]
R=random.Random(5); T0=[(int(st[a]),int(st[a]+nc[a])) for a in range(nl)]; L1=li.tolist()
def run(x,beta,steps):
    x=x.tolist(); acc=0
    for _ in range(steps):
        i=free[int(R.random()*len(free))]; k=mates[i]; j=k[int(R.random()*len(k))]
        a,b=x[i],x[j]
        if a==b: continue
        s,e=T0[L1[i]]; u,v=T0[L1[j]]; Ma,Mb=ML[a],ML[b]; d=0.
        for t in range(s,e):
            if t!=i: y=x[t]; d+=(Mb[y]-Ma[y])/(e-s-1)
        for t in range(u,v):
            if t!=j: y=x[t]; d+=(Ma[y]-Mb[y])/(v-u-1)
        if d>=0 or R.random()<math.exp(beta*d): x[i],x[j]=b,a; acc+=1
    return np.array(x)
import collections
class Lazy(dict):
    def __missing__(s,k): v=M[k].tolist(); s[k]=v; return v
ML=Lazy(); real_=stats(ids); print(ver,"unlikeness real",round(real_[0],4)); x=run(ids,0,12*len(g)); N0=[]
for _ in range(12): x=run(x,0,3*len(g)); N0.append(stats(x))
lo,hi=0.,40.
for _ in range(9):
    b=(lo+hi)/2; x=run(x,b,5*len(g)); m=np.mean([stats(x:=run(x,b,2*len(g)))[0] for _ in range(2)]); lo,hi=(b,hi) if m>real_[0] else (lo,b)
print("strength",round(b,2),flush=True); S=[];P={k:[] for k in("other page",)}; pl=collections.defaultdict(list); rng=np.random.default_rng(3); pool=collections.defaultdict(list)
for t,i in enumerate(ids): pool[c["bl"][t],c["ln"][t]].append(i)
for r in range(NS):
    x=run(x,b,3*len(g)); S.append(stats(x))
    if r<30:
        for q in(.1,.25,.5,1.):
            y=x.copy()
            for a in np.where(rng.random(nl)<q)[0]: t=st[a]+rng.integers(nc[a]); k=pool[c["bl"][t],c["ln"][t]]; y[t]=k[rng.integers(len(k))]
            pl[q].append(stats(y))
S=np.array(S);N0=np.array(N0); m,s=S.mean(0),S.std(0)
for i,n in enumerate(SN): print(f"{n:46s} real {real_[i]:.4f} | free shuffle {N0[:,i].mean():.4f} | lines kept as alike {m[i]:.4f} +- {s[i]:.4f}, z {(real_[i]-m[i])/s[i]:+.1f} | random word of the block put in 10/25/50/100% of lines: z "+" ".join(f"{((np.array(pl[q])[:,i]-m[i])/s[i]).mean():+.1f}" for q in pl))
# first word and gallows: 0/1/2+ sharing words, shuffles keep page and top line
f=np.unique(li,return_index=True)[1]; top=np.array([L[a]["top"] for a in c["u"]],int); G=KF["gallows"]; fw=np.array([G(L[a]["w"][0]) if "U" not in L[a]["y"][0] else "" for a in c["u"]]); cw=np.array([G(w) for w in W0]); 
for lab,m in(("all places after the 2nd word",c["j"]>1),("from the 4th word",c["j"]>2)):
    o=[]
    for r in range(400):
        p=perm(c["pg"][f]*2+top,rng) if r else np.arange(nl); h=(fw[p][li]==cw)&(cw!="")&m; k=np.bincount(li,h,nl)[fw[p]!=""]; o.append([(k==0).mean(),(k==1).mean(),(k>1).mean(),k.mean()])
    o=np.array(o); print("words with the first word's gallows,",lab,": lines with 0/1/2+ "+" ".join(f"{a:.3f} (shuffled {b:.3f}, z {(a-b)/d:+.1f})" for a,b,d in zip(o[0],o[1:].mean(0),o[1:].std(0))))
# line number on page: which places and lines carry it
nn=np.array([L[a]["l"] for a in c["u"]]); z=c["Z"]["count"]
for nm in("AI","count"):
    if nm in c["Z"]:
        for q in "je":
            E=emat(c,c["Z"][nm],q); print("line number,",nm,q,"mean oddness at place (rows: line 1,2,3,4 of the page)",[[round(float(E[(nn==k),h].mean()),2) for h in range(1,7)] for k in range(4)])
