"""rerun the main test; brute-force check of the circle search; leftover with line edges held; page-changing and down-the-column tests with planted power"""
import sys; sys.path.insert(0,"kabbalah/tables")
from lib import *
import pickle
h=sys.argv[1]; OUT=lambda *a:print(*a,flush=True)
rng=np.random.default_rng(5)
if h=="1":
    # circle search check on 6 signs embedded brute force (7 signs)
    bad=0
    for _ in range(40):
        D=rng.normal(size=(1,7,7)).astype(np.float32); D=D-D.transpose(0,2,1); s=best_cycles(D)[0]; v=sum(D[0,i,s[i]] for i in range(7)); c=[0]
        while s[c[-1]]!=0 and len(c)<9: c.append(s[c[-1]])
        b=max(sum(D[0,p[i],p[(i+1)%7]] for i in range(7)) for p in ((0,)+q for q in itertools.permutations(range(1,7)))); bad+=len(c)!=7 or abs(v-b)>1e-3
    OUT("circle search errors in 40:",bad)
W=LAY[h][1]; r=run(W,h,seed=9); OUT(row("rerun ZL "+h,r)); Z,ST=pickle.load(open(f"kabbalah/tables/clean_{h}.pkl","rb"))
OUT("looks above ALL 30 chains, same look:",[(LOOK[i],round(float(r[1]["z"][i]),1),round(float(Z[:,i].max()),1)) for i in range(24) if r[1]["z"][i]>Z[:,i].max()])
OUT("same count for each chain against the other 29: mean",np.mean([(Z[k]>np.delete(Z,k,0).max(0)).sum() for k in range(30)]),"max",max((Z[k]>np.delete(Z,k,0).max(0)).sum() for k in range(30)))
# leftover, first two and last word of each line held
def zfix(t,K=60):
    S=slots(t); st=np.r_[0,np.flatnonzero(np.diff(t.line))+1]; ln=np.bincount(t.line); pos=np.arange(t.n)-st[t.line]; held=(pos<2)|(pos==ln[t.line]-1)
    def sh():
        o=np.arange(t.n); i=np.flatnonzero(~held); o[i]=i[np.lexsort((rng.random(len(i)),t.line[i]))]; return o
    X=np.array([mats(t,S,np.arange(t.n) if k==0 else sh()) for k in range(K+1)]); tr=X.reshape(-1,10,10); te=X[:,:,::-1].reshape(-1,10,10); s=best_cycles(tr-tr.transpose(0,2,1)); q=np.arange(len(tr))[:,None]; a=np.arange(10)[None]
    f=(te[q,a,s]-te[q,s,a]).sum(1).reshape(K+1,24,2).sum(2); return (f[0]-f[1:].mean(0))/np.maximum(f[1:].std(0),1)
zv=zfix(Text(W,h)); zc=np.array([zfix(Text(chain(h,100+s),h),40) for s in range(12)])
for i in range(7): OUT("  edges held",LOOK[i],"Voynich %.1f chains %.1f to %.1f"%(zv[i],zc[:,i].min(),zc[:,i].max()))
# --- order may change every page: one-way excess inside each page, no fixed circle needed. D=sum over pages, pairs of (Nab-Nba)^2-(Nab+Nba)
def nbr(t):
    st=np.r_[0,np.flatnonzero(np.diff(t.line))+1]; ln=np.bincount(t.line); pos=np.arange(t.n)-st[t.line]; ok=(t.line<t.line.max()); nx=np.where(ok,t.line+1,0); g=ok&(pos<ln[nx]); a=np.flatnonzero(g); b=st[nx[a]]+pos[a]; m=t.page[a]==t.page[b]; return a[m],b[m]
def oneway(t,K=100):
    R,Full,_=slots(t); pr={"next":(np.flatnonzero(t.page[:-1]==t.page[1:]),)*2,"below":nbr(t)}; pr["next"]=(pr["next"][0],pr["next"][1]+1); P=t.page.max()+1; res={}
    for name,(a,b) in pr.items():
        def sc(o):
            x=t.id[o]; v=[]
            for f in Full:
                u=f[x[a]].astype(np.int64); w=f[x[b]].astype(np.int64); m=u!=w; n=4000; lo,hi=np.minimum(u,w)[m],np.maximum(u,w)[m]; sg=np.where(u[m]<w[m],1,-1); k=(t.page[a][m]*n+lo)*n+hi; _,iv=np.unique(k,return_inverse=True); d=np.bincount(iv,sg); c=np.bincount(iv); v.append((d*d-c).sum())
            return np.array(v)
        o=np.arange(t.n); V=sc(o); N=np.array([sc(shuf(t,t.line if name=="next" else t.page,rng)) for _ in range(K)]); res[name]=(V-N.mean(0))/N.std(0)
    return res
def big(W,kind,s,R):
    """rings of the 25 commonest parts. kind: free/copied; pagekey: a new ring order each page; below: step taken from the word above"""
    t=Text(W,h); C=[[x for x,_ in Counter(parts(w)[j] for w in W if len(w)>=3).most_common(25)] for j in range(3)]; j=R.randrange(3); c=C[j]; R.shuffle(c); out=list(W); pg=-1; done=0
    up={int(b):int(a) for a,b in zip(*nbr(t))}
    for i in range(t.n):
        if t.page[i]!=pg:
            pg=t.page[i]; 
            if "pagekey" in kind: R.shuffle(c)
            nx={x:c[(q+1)%len(c)] for q,x in enumerate(c)}
        k=up.get(i) if "below" in kind else i-1 if i else None
        if k is None or R.random()>=s: continue
        p=list(parts(out[k]))
        if p[j] not in nx: continue
        q=p if "copied" in kind else list(parts(out[i])); q[j]=nx[p[j]]; out[i]="".join(q); done+=1
    return out,done/t.n
v=oneway(Text(W,h),200); OUT("one-way inside a page, any order; places first,second,last-1,last,beg,mid,end"); [OUT("  Voynich",k,x.round(1)) for k,x in v.items()]
cl=[oneway(Text(chain(h,100+s),h),60) for s in range(12)]
MK={k:max(max(c[k].max() for c in cl)+.5,4) for k in v}
for k in v: OUT("  chains ",k,"highest by place",np.max([c[k] for c in cl],0).round(1),"mark %.1f"%MK[k])
for n,w in yard(h).items():
    if "chain" not in n: q=oneway(Text(w,h),60); OUT("  ",n,{k:round(float(x.max()),1) for k,x in q.items()})
for kind in("free","copied","free pagekey","copied pagekey","free below","copied below"):
    for s in((.1,.2,.4) if "free" in kind else (.05,.1,.2)):
        g=[];z=[];e=[]
        for i in range(6):
            w,d=big(chain(h,300+i),kind,s,random.Random(i)); t=Text(w,h); e.append(d); g.append(oneway(t,40)); z.append(steps(t,rng,25)["zmax"])
        OUT(f"plant 25-part ring {kind:15s} {100*s:3.0f}% (really changed {100*np.mean(e):4.1f}%): study's step test z {np.mean(z):5.1f} found {sum(x>=ST for x in z)}/6; one-way next z {np.mean([x['next'].max() for x in g]):6.1f} found {sum(x['next'].max()>=MK['next'] for x in g)}/6; below z {np.mean([x['below'].max() for x in g]):6.1f} found {sum(x['below'].max()>=MK['below'] for x in g)}/6")
