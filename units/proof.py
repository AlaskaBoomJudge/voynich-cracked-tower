from units import *
F={"Pliny":"data__voynich-units__herbal__pliny_the_elder.naturalis_historia.part.5.books_21-25.tess","Italian":"data__voynich-units__italian__26166.txt","German":"lm_german.txt","Caesar":None}
def txt(n):
    if n=="Caesar":
        import glob; g=[x for x in glob.glob(os.path.join(controls.D,"*aesar*")) if "naibbe" not in x.lower()]; return controls.words(os.path.basename(g[0]))[:10500] if g else None
    return controls.words(F[n])[:10500]
def job(a):
    n,kind,x,y=a; W=txt(n)
    if W is None: return None
    if kind=="planted": W=[w.replace(x,y) for w in W]; u=y
    else: u=x
    r=company(W,u)
    if not r: return None
    L,b=base(W); return n,kind,f"{x}->{y}" if y else x,r,swap(W,u,L)/b
if __name__=="__main__":
    J=[]
    for n in F:
        W=txt(n)
        if W is None: print("no text for",n); continue
        c=[x for x,_ in collections.Counter("".join(W)).most_common(20)]; r=random.Random(3)
        for x in c[2:14:2]: y=r.choice([q for q in c[1:9] if q!=x]); J.append((n,"planted",x,y+y))
        for x in c[3:12:3]: q=r.sample([z for z in c[:9] if z!=x],2); J.append((n,"planted",x,q[0]+q[1]+q[1])); J.append((n,"planted",x,q[0]+q[1]))
        J+=[(n,"real double",x+x,None) for x in "lstcfrpnm"]+[(n,"real tight group",x,None) for x in("qu","ch","que","ein","sch","ck","tur","ent","ie","ei","gli","er","en","us","um","ae","di","che")]
    with Pool(4) as p: R=[x for x in p.map(job,J,chunksize=2) if x]
    for k in("planted","real double","real tight group"):
        print("\n"+k+": gain in bits for each use, looking back 1 | 2, and swap share against ordinary letters")
        for n,_,x,(m,a,b),s in sorted((r for r in R if r[1]==k),key=lambda r:-r[3][1]): print(f"  {n:8s}{x:9s} uses {m:5d}  {a:+.2f} | {b:+.2f}   swap {s:.2f}")
    P=[r for r in R if r[1]=="planted"]
    for k in("real double","real tight group"):
        Q=[r for r in R if r[1]==k]; print("chance a planted letter scores above a",k,":",[round(float(np.mean([f(p)>f(q) for p in P for q in Q])),2) for f in(lambda r:r[3][1],lambda r:r[3][2],lambda r:r[4])],"(back 1, back 2, swap)")
