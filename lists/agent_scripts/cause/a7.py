from a5f import *
import sys
rr.seed(int(sys.argv[1]));t0=time.time()
if sys.argv[1]=="100": # which rules
    H0=[s for s in X if s.odd];H1=[s for s in X if not s.odd];Z0,_=design(H0);Z1,_=design(H1)
    B={b:np.arange(off[b],off[b]+k) for b,k in blocks}
    st_=lambda *k:np.concatenate([B[x] for x in k])
    for t,u,lam in(("start-start",st_("ss"),30),("end-start (join)",st_("es"),30),("end-end",st_("ee"),30),("start-end",st_("se"),30),("length-length",st_("ll"),30),("all four class tables",st_("ss","es","se","ee"),30),("all neighbour",nb,30)):
        a,b=fit(Z0,u,lam),fit(Z1,u,lam);A0,c0,*_=simpage(H0,b,15);A1,c1,*_=simpage(H1,a,15);E=(A0+A1).mean(0);cn=c0+c1
        g=1000*((ll(Z1,a)*Z1.shape[0]+ll(Z0,b)*Z0.shape[0])/(Z0.shape[0]+Z1.shape[0])+math.log(2))
        print(f"{t:24s} held-out gain {g:6.1f} lag1..4 "+" ".join(f"{100*E[:,h].sum()/cn[:,h].sum():+.2f}" for h in range(4)),round(time.time()-t0),flush=True)
else:
    ba=fit(design(X)[0],use,30);D_=[]
    for k in range(9):
        _,_,_,_,o=simpage(X,ba,1,30);Y=reorder(X,X,o);r=pipeline(Y,(30,),8,False)[30];D_.append([r[2][0],r[2][1],r[2][2]]);print(k,np.round(D_[-1],2),round(time.time()-t0),flush=True)
