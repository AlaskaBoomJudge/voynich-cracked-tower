from core import *
for n,L in(("V",V),("sal7",write(book("salamanca"),(lambda m:lambda w,r:m[w])(own(book("salamanca"),7,1)),5,st=3))):
    t=time.time(); a=run(L,perms=40); t1=time.time(); b=jf.run(L,perms=40); print(n,a["K"],b["K"],a["var"],b["var"],a["z"],b["z"],t1-t,time.time()-t1)
    print(looks(L),carry(L))
print("IT",looks(IT),carry(IT)); print("lseam",looks(lseam(V,1)),carry(lseam(V,1)))
b=book("salamanca"); m=own(b,7,1)
for k in((0,0,0),(.5,.5,.5),(1,1,1)):
    L=write(b,lambda w,r:m[w],5,3,*k); print(k,looks(L),carry(L))
