from dress import *
def rg(src,V,G,c,seed):
    r=random.Random(seed); s=[w for w,_ in collections.Counter(src).most_common()]; m={w:(G[i] if i<len(G) else r.choice(G[len(G)//2:])) for i,w in enumerate(s)}
    return like([r.choices(m[w],[c[z] for z in m[w]])[0] for w in src],V)
def euph(src,V,G,c,seed,quant=True):
    """choose the spelling by the seam habit of the Voynich: count of (last two, first two) over chance"""
    r=random.Random(seed); q=collections.Counter(); a=collections.Counter(); b=collections.Counter()
    for x in V:
        for u,v in zip(x,x[1:]): q[u[-2:],v[:2]]+=1; a[u[-2:]]+=1; b[v[:2]]+=1
    N=sum(a.values()); base=qmap(src,V,G,c,seed); of={w:g for g in G for w in g}; O=[]
    for x in base:
        o=[]
        for w in x:
            g=of[w]; o.append(w if not o else r.choices(g,[c[z]*(q[o[-1][-2:],z[:2]]+.5)/(a[o[-1][-2:]]*b[z[:2]]/N+.5) for z in g])[0])
        O.append(o)
    return O
V=T4("Voynich_ZL_23"); T={}
def perp(src,t):
    f=flat(t); n=len(f); src=src[:n]; j=collections.Counter(zip(src,f)); s=collections.Counter(src); h=lambda c:-sum(v/n*math.log2(v/n) for v in c.values()); return 2**(h(j)-h(s)),2**(h(j)-h(collections.Counter(f)))
G2=groups(V,2,"twin"); G3=GR(V,"Q3"); H5=groups(V,5,"rand"); H10=groups(V,10,"rand")
if __name__=="__main__":
    for s in SRC:
        src=flat(T4(SRC[s]))[:21700]; T[s+"_R2"]=rg(src,V,*G2,1); T[s+"_R3"]=rg(src,V,*G3,1); T[s+"_H5"]=euph(src,V,*H5,1); T[s+"_H10"]=euph(src,V,*H10,1)
        for v in("Q1","Q3","Q5"): t=qmap(src,V,*GR(V,v),1); print(s,v,"forms per real word %.2f, real words per form %.2f"%perp(src,t))
        for v in("R2","R3","H5","H10"): print(s,v,"forms per real word %.2f, real words per form %.2f"%perp(src,T[s+"_"+v]))
    sys.stdout.flush(); measure(T,"D")
    V1=T4("Voynich_ZL_1"); T={}
    for s in("egerton","dutch"): T.update({"small_"+k:v for k,v in build(s,V1,["T1","Q3","F50","L25","L10"]).items()})
    measure(T,"D1")
    T={n:T4(n) for n in("Voynich_ZL_23","Voynich_IT_23","Voynich_ZL_1","Voynich_IT_1","seam_ZL_23_1","selfcopy_1","selfcopy_2","Vienna_4135_Latin","latin_torrella_imagini","Brussels_3093-95_Dutch","Vienna_2875_German","F065_book_of_wisdom_German")}
    print("blocks of 250 words"); measure(T,"D250",full=False,B=250)
