import core; from core import *
raw=open(FILES["ZL"],encoding="utf8").read(); un=lambda w:w
for f in FILES: 
    t=open(FILES[f],encoding="utf8",errors="replace").read(); L=re.findall(r"(?m)^<f33v\.[^>]*>\s*(.*)",t); print(f,"f33v"); [print("  ",x) for x in L]
P,_=load("ZL"); B=Book(P); ix={n:i for i,n in enumerate(B.names)}
def ends(n,c,where=-1):
    L=dict(P)[n]; e=sum(l[0][-1].endswith(c) for l in L); m=sum(w.endswith(c) for l in L for w in l[0][:-1]); return e,len(L),m,sum(len(l[0])-1 for l in L)
def rate(c,g,skip):
    e=[ends(n,c) for n in B.names if n!=skip and B.G[ix[n]]==g]; e=np.sum(e,0); return e[0]/e[1],e[2]/e[3]
for n,c in(("f24r","m"),("f24r","s"),("f93r","s"),("f54r","m"),("f54r","s"),("f93r","m"),("f96v","s")):
    e=ends(n,c); r=rate(c,"1H",n); print(n,"words ending in",c,": at line end %d of %d (peers would give %.1f); elsewhere %d of %d (%.1f)"%(e[0],e[1],r[0]*e[1],e[2],e[3],r[1]*e[3]))
# same test with line ends removed / uncertain spaces joined / words beside drawings removed
def variant(kind):
    t=raw
    if kind=="uncertain spaces joined": t=re.sub(r",(?=[^>]*$)","",t,flags=re.M) if 0 else "\n".join((l[:l.find(">")+1]+l[l.find(">")+1:].replace(",","") if re.match(r"<f[^>]*,",l) else l) for l in t.split("\n"))
    open("weirdpages/_tmp.txt","w",encoding="utf8").write(t); FILES["V"]="weirdpages/_tmp.txt"; Q,_=load("V")
    if kind=="last word of every line dropped": Q=[(n,[(l[0][:-1],l[1],l[2]) for l in L if len(l[0])>1]) for n,L in Q]
    return Q
ten="f76r f58r f96v f70r2 f33v f116r f105v f93r f90r1 f24r".split()
for k in("uncertain spaces joined","last word of every line dropped"):
    b=Book(variant(k)); S=sum(tot(final(b.score(m,60))[0]) for m in("whole","peers"))/2; r=np.argsort(np.argsort(-S))+1; print(k,{n:(int(r[b.names.index(n)]),round(S[b.names.index(n)],2)) for n in ten},"top ten:",[b.names[i] for i in np.argsort(-S)[:10]])
import os; os.remove("weirdpages/_tmp.txt")
# twin check with late scribe 1 pages as the comparison for the late ones
from twins import *
old=core.GMEM; late={n for i,n in enumerate(B.names) if (B.G[i]=="1H" and i>=ix["f87r"])}
import twins
B.G=["1P" if n in late else g for n,g in zip(B.names,B.G)]; I,J,s,a,b,Sh,mu,W=pairs(B); 
rk=np.argsort(np.argsort(-s))+1
for p in(("f87r","f96v"),("f40v","f107v"),("f22v","f36v"),("f80r","f111v"),("f54r","f93r"),("f14v","f36v")):
    k=[q for q in range(len(s)) if (B.names[I[q]],B.names[J[q]])==p][0]; print("late pages grouped with jars:",p,round(s[k],2),"rank",rk[k],"cos",round(a[I[k],J[k]],2),round(b[I[k],J[k]],2))
