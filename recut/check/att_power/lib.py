import os,sys,random,collections,subprocess,glob,math,json,numpy as np
P="PROJECT/recut/"; W=os.path.dirname(os.path.abspath(__file__))+"/"
def rd(f): return [x for l in open(f,encoding="utf-8") if (x:=l.split())]
T4=lambda n:rd(P+f"texts4/{n}~0~0.txt"); T1_=lambda n:rd(P+f"texts/{n}.txt")
flat=lambda L:[w for x in L for w in x]
def like(w,L):
    o=[];i=0
    for x in L:
        if i>=len(w): break
        o.append(w[i:i+len(x)]); i+=len(x)
    return o
def eights(w): return [w[i:i+8] for i in range(0,len(w),8)]
def swap(L,seed,e,B=1000):
    r=random.Random(seed); O=[list(x) for x in L]; st=0; ch=0
    while st<len(L):
        n=0; en=st
        while en<len(L) and n<B: n+=len(L[en]); en+=1
        g=collections.defaultdict(list)
        for i in range(st,en):
            for j,w in enumerate(L[i]): g[(0 if j==0 else 2 if j==len(L[i])-1 else 1,w[:e],w[-e:],min(len(w),e)) if e else (0 if j==0 else 2 if j==len(L[i])-1 else 1)].append((i,j))
        for p in g.values():
            q=p[:]; r.shuffle(q)
            for (i,j),(a,b) in zip(p,q): O[i][j]=L[a][b]; ch+=L[a][b]!=L[i][j]
        st=en
    return O,ch/sum(map(len,L))
def seam(L,seed):
    r=random.Random(seed); q=collections.defaultdict(collections.Counter); by=collections.defaultdict(list)
    F=[x[0] for x in L]
    for x in L:
        for i,w in enumerate(x):
            by[w[:2]].append(w)
            if i: q[x[i-1][-2:]][w[:2]]+=1
    O=[]
    for x in L:
        o=[]
        for i in range(len(x)):
            c=q.get(o[-1][-2:]) if i else None
            o.append(r.choice(by[r.choices(list(c),list(c.values()))[0]]) if c else r.choice(F))
        O.append(o)
    return O
def Hin(L,e):
    c=collections.Counter(flat(L)); g=collections.Counter()
    for w,v in c.items(): g[w[:e],w[-e:],min(len(w),e)]+=v
    n=sum(c.values()); return -sum(v*math.log2(v/g[w[:e],w[-e:],min(len(w),e)]) for w,v in c.items())/n
def measure(T,tag,full=True,B=1000,batch=40):
    O=W+"tmp_"+tag+"/"; os.makedirs(O,exist_ok=True); C={}; keys=[]
    def put(n,k,L): open(f"{O}{n}~{k}.txt","w",encoding="utf-8",newline="\n").write("\n".join(" ".join(x) for x in L if x)); keys.append(f"{O}{n}~{k}.txt")
    out=open(W+"res_"+tag+".txt","a",encoding="utf-8"); R={}
    names=list(T)
    for z in range(0,len(names),5):
        keys.clear()
        for n in names[z:z+5]:
            L=T[n]; put(n,"base",L)
            for e,ks in((1,(1,2)),(2,(1,2,3))):
                for k in ks: x,c=swap(L,k,e,B); C[n,e,k]=c; put(n,f"e{e}{k}",x)
            if full:
                for k in(1,2): put(n,f"s{k}",swap(L,k,0,500)[0])
                for k in(1,2): put(n,f"m{k}",seam(L,k)); put(n,f"ms{k}",swap(seam(L,k),k,0,500)[0])
        for l in subprocess.run([W+"cost.exe","4"]+keys,capture_output=True,text=True,encoding="utf-8",errors="replace").stdout.split("\n"):
            q=l.rsplit(" ",2)
            if len(q)==3: n,k=q[0].rsplit("~",1); R[n,k]=float(q[2])
        for f in keys: os.remove(f)
        for n in names[z:z+5]:
            L=T[n]; w=flat(L); b=R[n,"base"]; cn=collections.Counter(w); d1=[(R[n,f"e1{k}"]-b)/max(C[n,1,k],1e-9) for k in(1,2)]; d2=[(R[n,f"e2{k}"]-b)/max(C[n,2,k],1e-9) for k in(1,2,3)]
            m1,m2=np.mean([C[n,1,k] for k in(1,2)]),np.mean([C[n,2,k] for k in(1,2,3)]); s=f"{n:34s} {len(w):6d} kinds {len(cn):5d} top100 {100*sum(v for _,v in cn.most_common(100))/len(w):3.0f}% bits {b:6.2f} | deep1 {np.mean(d1):6.3f} ({min(d1):.3f}-{max(d1):.3f}; {100*m1:2.0f}% moved; per word {np.mean(d1)*m1:.3f}; share {100*np.mean(d1)*m1/max(Hin(L,1),1e-9):4.1f}%) | deep2 {np.mean(d2):6.3f} ({min(d2):.3f}-{max(d2):.3f}; {100*m2:2.0f}%; per word {np.mean(d2)*m2:.3f}; share {100*np.mean(d2)*m2/max(Hin(L,2),1e-9):4.1f}%)"
            if full: D=np.mean([R[n,f"s{k}"] for k in(1,2)])-b; Sd=np.mean([R[n,f"ms{k}"]-R[n,f"m{k}"] for k in(1,2)]); s+=f" | D {D:6.3f} seam share {100*Sd/D:4.0f}%"
            print(s,flush=True); out.write(s+"\n"); out.flush()
