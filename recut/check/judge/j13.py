s=open(__import__("os").path.dirname(__import__("os").path.abspath(__file__))+"/j5.py",encoding="utf-8").read().split("def habit")[0]; exec(s)
import math
c=collections.Counter(fl(V)); ty=[w for w,_ in c.most_common()]
def stock(sr,k,st,seed):
    r=random.Random(seed); b=[]
    for i in range(0,len(ty),60): x=ty[i:i+60]; r.shuffle(x); b+=x
    G=[b[i:i+k] for i in range(0,len(b),k)]; G.sort(key=lambda g:-sum(c[w] for w in g)); cum=np.cumsum([sum(c[w] for w in g) for g in G]); N=cum[-1]
    s=collections.Counter(sr); n=len(sr); ks=list(s); r.shuffle(ks); ks.sort(key=lambda w:-s[w]); a0=0; iv={}
    for w in ks: iv[w]=(a0,s[w]); a0+=s[w]
    O=[]
    for x in like(sr,V):
        o=[]
        for w in x:
            p,l=iv[w]; g=G[min(len(G)-1,int(np.searchsorted(cum,(p+r.random()*l)*N/n,side="right")))]; o.append(r.choices(g,[c[z]*(PM(o[-1],z)**st if o else 1) for z in g])[0])
        O.append(o)
    f=fl(O); j=collections.Counter(zip(sr,f)); h=lambda q:-sum(v/n*math.log2(v/n) for v in q.values()); amb=2**(h(j)-h(collections.Counter(f))); return O,amb
def sh(w,k): w=list(w); random.Random(k).shuffle(w); return w
T={}
for n in("egerton","dutch","german137"):
    for k in(1,2): t,am=stock(sh(src(n),k),5,2,6100+k); T[f"{n}_stock_5f_s2_SHUFFLED_{k}"]=t
    t,am=stock(src(n),5,2,6101); T[f"{n}_stock_5f_s2_amb{am:.1f}_seed2"]=t
profile(T,"j13.txt",threads=6)
