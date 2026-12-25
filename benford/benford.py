import sys; exec(open("cube/data.py",encoding="utf8").read().split("nice=lambda")[0])
def roman(n):
    o=""
    for v,s in((1000,"m"),(900,"cm"),(500,"d"),(400,"cd"),(100,"c"),(90,"xc"),(50,"l"),(40,"xl"),(10,"x"),(9,"ix"),(5,"v"),(4,"iv"),(1,"i")):
        while n>=v: o+=s;n-=v
    return o
N={"spread-out numbers 1-9999":np.maximum(1,(10**rng.uniform(0,4,M)).astype(int)),"even numbers 1-999":rng.integers(1,1000,M)}
lat=T["Latin medicine"]; ids={}; N["Latin as list numbers"]=np.array([ids.setdefault(w,len(ids)+1) for w in lat])
for k,v in N.items(): T["NUM "+k]=[str(x) for x in v]
for k,v in N.items(): T["ROM "+k]=[roman(int(x)) for x in v]
B1=np.log10(1+1/np.arange(1,10)); 
def pos(ws,i):
    c=Counter(w[i] for w in ws if len(w)>(i if i>=0 else 0)); v=np.array(sorted(c.values(),reverse=True),float); return v/v.sum()
def gap(p,q): m=max(len(p),len(q)); a,b=np.zeros(m),np.zeros(m); a[:len(p)]=p; b[:len(q)]=q; return 50*abs(a-b).sum()
print(f"{'':36s}first sign: top five shares, gap to Benford (all words / different words) | 2nd place top share, kinds for 95% | last place top share, kinds for 95%")
for t,w in T.items():
    a=pos(w,0); b=pos(list(set(w)),0); s=pos(w,1); l=pos(w,-1); k=lambda p:int((np.cumsum(p)<.95).sum())+1
    print(f"{t:36s}"+" ".join(f"{100*x:3.0f}" for x in a[:5])+f"  gap {gap(a,B1):3.0f} /{gap(b,B1):3.0f} | {100*s[0]:3.0f}% {k(s):2d} | {100*l[0]:3.0f}% {k(l):2d}",flush=True)
print("Benford itself: 30 18 12 10 8 | 12% 10 | 10% 10")
def near(w,S): # one sign changed, dropped or added
    al=set("".join(S)); 
    return any(w[:i]+w[i+1:] in S for i in range(len(w))) or any(w[:i]+c+w[i+1:] in S for i in range(len(w)) for c in al) or any(w[:i]+c+w[i:] in S for i in range(len(w)+1) for c in al)
print(f"\n{'words used once':36s} % of vocabulary | spelled wholly by known habits | one sign from a word used 5+ times | both, per 1,000 running words")
for t,w in T.items():
    c=Counter(w); tri=Counter(); g=lambda x:{("^"+x+"$")[i:i+3] for i in range(len(x))}
    for x in c:
        for q in g(x): tri[q]+=1
    one=[x for x in c if c[x]==1]; S={x for x in c if c[x]>=5}; ok=[all(tri[q]>=6 for q in g(x)) for x in one]; nr=[near(x,S) for x in one]; print(f"{t:36s}{100*len(one)/len(c):5.0f} | {100*np.mean(ok):4.0f} | {100*np.mean(nr):4.0f} | {1000*np.mean([a and b for a,b in zip(ok,nr)])*len(one)/len(w):4.0f}",flush=True)
