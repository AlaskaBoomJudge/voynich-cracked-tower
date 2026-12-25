# do words cling to one paragraph?  pairs of the same word inside one paragraph / expected when words are dealt over paragraphs
from common import *
rng=np.random.default_rng(4)
def loose(w): return re.sub("i+","i",re.sub("e+","e",w))
def row(name,w,par,page,reps=300,lo=2,hi=12):
    x=np.unique(np.array(w),return_inverse=True)[1]; p=np.unique(par,return_inverse=True)[1]; g=np.unique(np.array(page),return_inverse=True)[1]
    f=np.bincount(x); k=(f>=lo)&(f<=hi); P=p.max()+1; ks=k[x]
    def st(x):
        m=k[x]; c=np.bincount(np.unique(x[m]*np.int64(P)+p[m],return_inverse=True)[1]); t=np.unique(x[m]*np.int64(P)+p[m])
        # words with at least 3 uses of which over half sit in one paragraph
        mx=np.zeros(len(f),int); np.maximum.at(mx,t//P,c); tied=((f>=3)&(f<=hi)&(mx*2>f)).sum()
        return (c*(c-1)//2).sum(),tied
    o=st(x); A=np.array([st(rng.permutation(x)) for _ in range(reps)]); s0=np.argsort(g,kind="stable"); B=[]
    for _ in range(reps): y=np.empty_like(x); y[s0]=x[np.lexsort((rng.random(len(x)),g))]; B.append(st(y))
    B=np.array(B); q=lambda o,M,i:f"{o[i]:5d} vs {M[:,i].mean():6.1f} (x{o[i]/max(M[:,i].mean(),.1):4.2f}, z {(o[i]-M[:,i].mean())/M[:,i].std():+5.1f})"
    print(f"{name:26s} {len(w):5d} words {P:3d} paras | same-word pairs {q(o,A,0)} | tied words {q(o,A,1)} | dealt inside page: pairs {q(o,B,0)}",flush=True)
def flat(V): 
    r=[(x,l.para,l.page) for l in V for x in l.words if x]; return [a for a,_,_ in r],np.array([b for _,b,_ in r]),[c for _,_,c in r]
V=voy(ZL); rec=[l for l in V if l.sec=="S" and l.lang=="B"]; plen=[len([1 for l in rec if l.para==q for x in l.words if x]) for q in sorted({l.para for l in rec})]
for nm,f in(("ZL",ZL),("IT",IT)):
    V=voy(f)
    for t,c in(("recipes",lambda l:l.sec=="S" and l.lang=="B"),("baths",lambda l:l.sec in"BT" and l.hand=="2"),("herbal A",lambda l:l.sec=="H" and l.lang=="A"),("hand 1 all",lambda l:l.hand=="1")):
        w,a,p=flat([l for l in V if c(l)]); row(nm+" "+t,w,a,p)
        if t!="hand 1 all": row(nm+" "+t+" loose",[loose(x) for x in w],a,p)
        # one half-page = one block, for paragraphs too short
print("-- real recipes, cut to the Voynich recipe paragraph lengths")
def cut(U):  # U: list of (words,page)
    w=[];a=[];p=[];i=0
    for ws,pg in U:
        n=plen[i%len(plen)]
        if len(ws)<min(n,12): continue
        z=ws[:n]; w+=z; a+=[i]*len(z); p+=[i//12]*len(z); i+=1
        if len(w)>=10900: break
    return w,np.array(a),p
for b in BOOKS:
    for wr in(False,True):
        C=corema(b,wr); d=collections.OrderedDict()
        for l in C: d.setdefault(l.para,([],l.page))[0].extend(l.words)
        w,a,p=cut(list(d.values()))
        if len(w)>3500: row(b+(" as written" if wr else ""),w,a,p)
pl=[re.findall(r"[^\W\d_]+",re.sub(r"^<[^>]*>","",x).lower()) for x in open(TEXTS["Pliny"],encoding="utf-8")]; row("Pliny sections",*cut([(x,0) for x in pl]))
for t in("Italian","Simplic.","Notoria","Linnaeus"):
    w=words_of(TEXTS[t])[2000:]; U=[];i=0;k=0
    while i<14000 and i<len(w): n=plen[k%len(plen)]; n=max(n,12); U.append((w[i:i+n],0)); i+=n;k+=1
    row(t+" cut blindly",*cut(U))
for t,f in GEN.items():
    w=[signs(x) for x in open(f,encoding="utf-8").read().split()]; U=[];i=0;k=0
    while i<14000: n=max(plen[k%len(plen)],12); U.append((w[i:i+n],0)); i+=n;k+=1
    row(t+" cut blindly",*cut(U))
