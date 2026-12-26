from lib import *
# content words, agreement proper
c100=lambda T:{w for w,_ in Counter(w for _,L in T for l in L for w in l).most_common(100)}
print("same | different. all pairs ; both words 4+ signs ; both 4+ and neither among the 100 commonest words ; both 5+")
for n in list(BOOK)+["Voynich","A","B","IT2a","skribe","skribeA","Naibbe","Timm"]:
    T=load(n); C=c100(T); F=[("all",None),("4+",lambda x:min(len(x["a"]),len(x["b"]))>3),("4+, no common",lambda x:min(len(x["a"]),len(x["b"]))>3 and x["a"] not in C and x["b"] not in C),("5+",lambda x:min(len(x["a"]),len(x["b"]))>4)]
    print(n)
    for lab,f in F:
        s=score(T,keep=f); q=score(T,keep=f,ctrl="start2"); print(f"   {lab:14s} pairs {s['n']:6d} {show(s)} | strict {show(q)}"); 
        if lab!="all": print("        "+cells(s,8,True),flush=True)
