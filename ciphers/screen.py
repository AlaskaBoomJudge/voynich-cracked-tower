"""Rules: PROTOCOL.md"""
from build import *
import jf,subprocess,tempfile,shutil as _sh; from multiprocessing import Pool
def order(L):
    d=tempfile.mkdtemp(); R={}; X={"b":L}
    for k in(1,2): X[f"s{k}"]=permute(L,300+k,500,K0)[0]; X[f"m{k}"]=sbook(L,400+k); X[f"n{k}"]=permute(X[f"m{k}"],500+k,500,K0)[0]
    for k,x in X.items(): open(f"{d}/{k}.txt","w",encoding="utf-8",newline="\n").write("\n".join(" ".join(y) for y in x))
    for l in subprocess.run([P+"cost.exe","1"]+[f"{d}/{k}.txt" for k in X],capture_output=True,text=True).stdout.split("\n"):
        q=l.split()
        if len(q)==3: R[q[0]]=float(q[2])
    _sh.rmtree(d); D=(R["s1"]+R["s2"])/2-R["b"]; return D,100*(R["n1"]+R["n2"]-R["m1"]-R["m2"])/2/D
def one(a):
    n,L=a; r=jf.run(L,perms=60); s=S(L); D,m=(np.nan,np.nan)
    if 'join 1' in n or n[0]=='VOYNICH':
        try: D,m=order(L)
        except KeyError: pass
    return n,len(s),len({w for _,w in s}),r["z"],tm(s)[0],D,m
def keyed(u,st,seed,B):
    O=[]; i=0; lay=[]; n=0; a=0
    for x in V+[None]:
        if x is None or n+len(x)>B:
            if lay: O+=cipher(u[a:a+n],st,seed*1000+i,lay=lay); i+=1; a+=n
            lay=[]; n=0
        if x is not None: lay.append(x); n+=len(x)
    return O
if __name__=="__main__":
    N=21753; J=[]
    for kind in("K1000","K250","S","P","L30"):
        for l in("latin","italian","german"):
            for st in(1,2):
                u=units(l,"L" if kind[0]=="K" else kind,N); nu=.3 if kind=="L30" else 0.; J.append(((kind,l,f"join {st}","message"),(keyed(u,st,40+st,int(kind[1:])) if kind[0]=="K" else cipher(u,st,40+st,nu))))
                if st==1 and kind[0]!="K": J.append(((kind,l,f"join {st}","shuffled"),cipher(random.Random(9).sample(u,len(u)),st,40+st,nu)))
    J+=[(("VOYNICH","ZL","",""),VO["ZL","23"]),(("VOYNICH","IT","",""),VO["IT","23"])]
    with Pool(6) as p:
        for n,k,kd,z,t,D,m in p.imap(one,J): print(f"{n[0]:8s}{n[1]:8s} {n[2]:7s} {n[3]:9s} {k:6d}w kinds {kd:5d} | repeat {z[0]:5.1f} groups {z[3]:5.1f} ({z[1]:.1f} {z[2]:.1f}) | tie {t:6.1f} | order {D:.3f} join {m:4.0f}%",flush=True)
