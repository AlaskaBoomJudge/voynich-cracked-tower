from lib import *
import shutil
class Job:
    """texts are lists of lines of words; one fixed sign table per family, so all versions of a text are coded alike"""
    def __init__(s,name): s.d=f"{W}/c_{name}"; shutil.rmtree(s.d,ignore_errors=True); os.makedirs(s.d); s.n=[]; s.tab={}
    def fam(s,f,L):
        c=collections.Counter(ch for x in L for w in x for ch in w); s.tab[f]={ch:chr(0x4E01+i) for i,(ch,_) in enumerate(sorted(c.items(),key=lambda t:(-t[1],t[0]))[:62])}
    def put(s,f,key,L,pre=None):
        t=s.tab[f]; g=lambda L:"\n".join(x for l in L if (x:=" ".join(y for w in l if (y:="".join(t.get(c,"") for c in w))))); k=f"{len(s.n):05d}"; s.n.append((f,)+key)
        open(f"{s.d}/{k}.txt","w",encoding="utf-8",newline="\n").write((g(pre)+"\n@\n" if pre else "")+g(L))
    def run(s,threads=2,tb=19):
        open(s.d+"/list","w").write("\n".join(f"{s.d}/{i:05d}.txt" for i in range(len(s.n)))); R={}
        for l in subprocess.run([W+"/cost2.exe",str(threads),str(tb),s.d+"/list"],capture_output=True,text=True).stdout.split("\n"):
            q=l.split("\t")
            if len(q)==3: R[s.n[int(q[0])]]=(float(q[2]),int(q[1]))
        shutil.rmtree(s.d); return R
def pshuf(L,seed,B=500):
    """project shuffle: within blocks of B words and place in line"""
    r=random.Random(seed); O=[list(x) for x in L]; st=0
    while st<len(L):
        n=0; e=st
        while e<len(L) and n<B: n+=len(L[e]); e+=1
        g=[[],[],[]]
        for i in range(st,e):
            for j in range(len(L[i])): g[0 if j==0 else 2 if j==len(L[i])-1 else 1].append((i,j))
        for p in g:
            q=p[:]; r.shuffle(q)
            for (i,j),(a,b) in zip(p,q): O[i][j]=L[a][b]
        st=e
    return O
nfd=lambda s:[(a,U.normalize("NFD",w)) for a,w in s]
def real(k): 
    n,t,f=[m for m in M if k in m[0]][0]; return nfd(join(f()))
