"""Deep order: what is lost when words are swapped only with words that begin and end alike. Rules: ../guides/WORD_TIES_PROTOCOL.md, second question."""
import sys,os; sys.argv=["x"]; HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,os.path.join(HERE,"..","guides")); os.chdir(os.path.join(HERE,"..","guides"))
import io,contextlib
with contextlib.redirect_stdout(io.StringIO()): from seamctl import *
import subprocess
def lines_(s):
    L=collections.OrderedDict()
    for a,w in s: L.setdefault(a,[]).append(w)
    return list(L.values())
def swap(L,seed,e,B=1000):
    r=random.Random(seed); O=[list(x) for x in L]; st=0; ch=0
    while st<len(L):
        n=0; en=st
        while en<len(L) and n<B: n+=len(L[en]); en+=1
        g=collections.defaultdict(list)
        for i in range(st,en):
            for j,w in enumerate(L[i]): g[0 if j==0 else 2 if j==len(L[i])-1 else 1,w[:e],w[-e:],min(len(w),e)].append((i,j))
        for p in g.values():
            q=p[:]; r.shuffle(q)
            for (i,j),(a,b) in zip(p,q): O[i][j]=L[a][b]; ch+=L[a][b]!=L[i][j]
        st=en
    return O,ch/sum(map(len,L))
T={}
for n,t,f in M: T[n.replace(",","").replace(" ","_")]=lines_(bare(join(f()))[:N])
for h in HID["latin"]: T[h[:22]]=lines_(lat(h))
for (e,h),s in VS.items(): T[f"Voynich_{e}_{h}"]=lines_(s[:N])
for (e,h),s in VS.items():
    for k in(1,2,3): T[f"seam_{e}_{h}_{k}"]=lines_(seam(s[:N],k))
for i in(1,2): T[f"selfcopy_{i}"]=lines_([(k//8,w) for k,w in enumerate([w for _,x in made(f"data__controls__selfcitation__selfcite_seed{i}.txt",N) for w in x])])
O="../recut/texts4"; os.makedirs(O,exist_ok=True); [os.remove(x) for x in glob.glob(O+"/*.txt")]; C={}
def put4(n,L): open(f"{O}/{n}.txt","w",encoding="utf-8",newline="\n").write("\n".join(" ".join(x) for x in L if x))
for n,L in T.items():
    put4(n+"~0~0",L)
    for e in(1,2):
        for k in range(1,5): x,c=swap(L,k,e); C[n,e,k]=c; put4(f"{n}~{e}~{k}",x)
R={}
fs=sorted(glob.glob(O+"/*.txt"))
for i in range(0,len(fs),60):
    for l in subprocess.run(["../recut/cost.exe",sys.argv[1] if len(sys.argv)>1 else "5"]+fs[i:i+60],capture_output=True,text=True,encoding="utf-8",errors="replace").stdout.split("\n"):
        q=l.split()
        if len(q)==3: n,e,k=q[0].rsplit("~",2); R[n,int(e),int(k)]=float(q[2])
print("deep order, bits lost for each word that changed (share of words that changed)")
for n in T:
    o=[]
    for e in(1,2):
        d=[(R[n,e,k]-R[n,0,0])/C[n,e,k] for k in range(1,5)]; o.append(f"{e} sign{'s' if e>1 else ' '} each end {np.mean(d):6.3f} (from {min(d):6.3f} to {max(d):6.3f}; {100*np.mean([C[n,e,k] for k in range(1,5)]):2.0f}%)")
    print(f"{n:42s} {sum(map(len,T[n])):6d} words | "+" | ".join(o),flush=True)
