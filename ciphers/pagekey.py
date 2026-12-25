"""Second test of PROTOCOL.md: do pairs of words come back inside a stretch?"""
from build import *; from screen import keyed; from process import maker
from multiprocessing import Pool
def pagerep(L,B,R=300,seed=4,pages=None):
    g=collections.defaultdict(list); a=[];b=[];st=[];n=0
    for i,x in enumerate(L):
        p=pages[i] if pages else n//B; n+=len(x)
        for j in range(len(x)-1): g[p,x[j][-2:],x[j+1][:2],0 if j==0 else 2 if j==len(x)-2 else 1].append(len(a)); a.append(x[j]); b.append(x[j+1]); st.append(p)
    ia=np.unique(a,return_inverse=True)[1]; ib=np.unique(b,return_inverse=True)[1].astype(np.int64); st=np.array(st,np.int64); W=ib.max()+1; key=(st*(ia.max()+1)+ia)*W
    sid=np.empty(len(a),int)
    for k,v in enumerate(g.values()): sid[v]=k
    o0=np.argsort(sid,kind="stable"); r=np.random.default_rng(seed)
    def sc(q): c=np.unique(key+q,return_counts=True)[1]; return (c*(c-1)//2).sum()
    t=sc(ib); Z=[]
    for _ in range(R): q=np.lexsort((r.random(len(a)),sid)); y=ib.copy(); y[o0]=ib[q]; Z.append(sc(y))
    Z=np.array(Z); return t,Z.mean(),(t-Z.mean())/Z.std()
def one(a): n,L=a; return n,[pagerep(L,B) for B in(250,1000)]
if __name__=="__main__":
    J=[]; N=21753
    for l in("latin","italian","german"):
        u=units(l,"L",N); q=random.Random(9).sample(u,len(u))
        for B in(250,1000):
            for s in(1,2): J.append(((f"key changes every {B}",l,f"join {s}"),keyed(u,s,40+s,B)))
            J.append(((f"same, letters shuffled, {B}",l,"join 1"),keyed(q,1,41,B)))
        J.append((("fixed key",l,"join 1"),cipher(u,1,41)))
    for e in("ZL","IT"):
        J+=[(("look-alike, page kept",e,str(k)),lseam(VO[e,"23"],850+k)) for k in range(3)]+[(("recalls recent word",e,str(k)),maker(VO[e,"23"],"memory",.28,k)) for k in(1,2,3)]
    J+=[(("self-copying",str(i),""),TX(f"selfcopy_{i}")) for i in(1,2)]
    with Pool(9) as p:
        for n,o in p.imap(one,J): print(f"{n[0]:32s}{n[1]:9s}{n[2]:7s} "+" | ".join(f"stretch {B}: {t:5d} repeats, luck {m:7.1f}, z {z:5.1f}" for B,(t,m,z) in zip((250,1000),o)),flush=True)
