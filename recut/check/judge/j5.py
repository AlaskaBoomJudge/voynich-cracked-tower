from prof import *
q=collections.Counter(); a=collections.Counter(); b=collections.Counter()
for x in V:
    for u,v in zip(x,x[1:]): q[u[-2:],v[:2]]+=1; a[u[-2:]]+=1; b[v[:2]]+=1
N0=sum(a.values()); PM=lambda u,z:(q[u[-2:],z[:2]]+.5)/(a[u[-2:]]*b[z[:2]]/N0+.5)
def habit(s,k,st,seed):
    """each real word owns up to k unrelated forms (min(k,1+count//3)), nobody else's; the writer picks the form that suits the end of the word before, strength st"""
    r=random.Random(seed); c=collections.Counter(s); ty=[w for w,_ in c.most_common()]; nf=[min(k,1+c[w]//3) for w in ty]; B=base_forms(V,sum(nf),seed); m={}; i=0
    for w,z in zip(ty,nf): m[w]=B[i:i+z]; i+=z
    O=[]
    for x in like(s,V):
        o=[]
        for w in x: g=m[w]; o.append(r.choice(g) if not o else r.choices(g,[PM(o[-1],z)**st for z in g])[0])
        O.append(o)
    back={z:w for w,g in m.items() for z in g}; assert [back[z] for z in fl(O)]==s[:len(fl(O))]; return O
T={f"{n}_{k}forms_strength{st}":habit(src(n),k,st,3000+k) for n in("egerton","torrella","dutch") for k in(5,10) for st in(1,2,4)}
profile(T,"j5.txt")
