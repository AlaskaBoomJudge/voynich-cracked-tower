from load import *
for t,f in(("ZL",ZL),("IT",IT)):
  for h in("1","2","3"):
    P=voy2(f,h); L=[l for p in P for l in p]; b=[l for l in L if "?" in l[0][0] or "@" in l[0][0]]
    pe=sum(bool(a[2] and not c[1]) for p in P for a,c in zip(p,p[1:]))
    Q=voy(f,h); T=[l for p in Q for l in p if l[1]]; N=[l for p in Q for l in p if not l[1]]
    g=lambda Z:sum(l[0][0][0] in "pf" for l in Z)/len(Z)
    print(t,h,"pages",len(P),"lines",len(L),"voy lines",sum(map(len,Q)),"marked top",len(T),"unreadable first word",len(b),"line after end mark not marked top",pe,"page-first line not top",sum(not p[0][1] for p in P),"types",Counter(l[3] for l in L).most_common(5),"p/f start: top %.2f others %.3f"%(g(T),g(N)))
    c=Counter(l[0][0][0] for l in N); d=Counter(ord(k)%5 for l in N for k in l[0][0][0]); print("   first signs",c.most_common(12),"key groups",d)
