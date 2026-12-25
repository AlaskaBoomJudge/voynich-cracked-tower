from own import *
rng=np.random.default_rng(4)
def runs(L,k):
    w=[x["w"] for x in L]; D=defaultdict(set)
    for i,x in enumerate(w):
        for a in range(len(x)-k+1):
            t=tuple(x[a:a+k])
            if "?" not in "".join(t): D[t].add(i)
    return len(set().union(*[v for v in D.values() if len(v)>1],set())),D
for f in("ZL","IT"):
    L=load(f); s=Bk(L,"S1"); 
    for k in(2,3,4):
        n,D=runs(L,k); r=[]
        for _ in range(30):
            p=s.perm(rng); M=[dict(w=[s.V[a] for a in s.id[p[s.pad[i]]] if a<len(s.V)]) for i in range(s.n)]; r.append(runs(M,k)[0])
        print(f,k,"-word runs: lines sharing one with another line",n,"of",len(L),"| lucky",np.mean(r).round(0),"max",max(r)," top",[(" ".join(t),len(v)) for t,v in sorted(D.items(),key=lambda q:-len(q[1]))[:4]] if k>2 else "")
    if f=="ZL":
        import glob
        for fn in sorted(glob.glob("data/raw/medieval_books/*.txt"))+["recut/texts/latin_clean.txt","data/raw/latin_verse/ovid_metamorphoses1_2.txt","data/raw/latin_verse/vergil_georgics.txt"]:
            t=re.findall(r"[^\W\d_]+",open(fn,encoding="utf8",errors="replace").read().lower()); N=s.N
            if len(t)<N: 
                if "verse" not in fn: continue
            t=t[:N]; M=[];k0=0
            for x in L:
                if k0+len(x["w"])>len(t): break
                M.append(dict(w=t[k0:k0+len(x["w"])])); k0+=len(x["w"])
            print("  book",fn.split("/")[-1].split("\\")[-1][:45],"lines",len(M),"share a 3-word run",runs(M,3)[0],"4-word",runs(M,4)[0])
