"""false alarm rate of the likelihood gains; gains with each sheet left out; style A spread on a fine scale; the other style B pages"""
from data import *; from c_model import *; import e_more,sys
if sys.argv[1]=="1":
    import f_calib_plant as fc
    for lab,a,w in(("no leaf effect (sheet .55)",(.55,0),"leaf"),("no sheet effect (leaf .8)",(0,.8),"sheet")):
        g=[]
        for i in range(500):
            L=full(Mod(fc.plant(*a),(.5,)),fc.sh,fc.tt,fc.uu); g.append(2*(L.max()-(L[...,0].max() if w=="leaf" else L[:,0].max())))
        g=np.array(g); x=10.51 if w=="leaf" else 6.18; y=13.19 if w=="leaf" else 5.37; print(lab,"gain from",w,"reaches the ZL value",x,":",(g>=x).sum(),"of 500; the IT2a value",y,":",(g>=y).sum(),"; 95th percentile %.2f"%np.percentile(g,95),flush=True)
else:
    P=load(Bg); sh=np.arange(0,1.01,.1); tt=np.arange(.55,1.9,.15); M=lambda Q:Mod(Q,(.3,.6))
    for s in sorted({(p["g"],p["s"]) for p in P}):
        L=full(M([p for p in P if (p["g"],p["s"])!=s]),sh,tt); print("without",s,"gain from sheet %.2f leaf %.2f best share %.1f"%(2*(L.max()-L[:,0].max()),2*(L.max()-L[...,0].max()),sh[L.max((0,2,3)).argmax()]),flush=True)
    for rd in("ZL","IT2a"):
        for lab,g in(("A",Ag),("plantsA",["plantsA"]),("B",Bg)):
            tt=np.arange(0,1.6,.05); L=full(Mod(load(g,rd)),np.array([0,.25,.5,.75,1.]),tt,np.array([0,.5,1.])); b=L.max(); f=lambda A:tt[A.max((0,1,3))>b-1.92]; print(rd,lab,"total SD (sheet+leaf+page) best %.2f, 95%% %.2f-%.2f; not counting sheet-only: share=0 best %.2f"%(tt[L.max((0,1,3)).argmax()],f(L).min(),f(L).max(),tt[L[:,0].max((0,2)).argmax()]),flush=True)
    e_more.other()
