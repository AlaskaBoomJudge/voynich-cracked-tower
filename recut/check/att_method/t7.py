from sw import *
Lh=HID["latin"]; mess=lambda h,k:bare(rebreak(abbr(latin(h,26000),k,"habits",.1),k,.1,.05))[:N]
v4=bare(cat(P4))[:N]; v4t=bare(cat(byn))[:N]; J=Job("t7"); C={}
T={"V4135":(v4,16),"V4135 true page order":(v4t,16),"Brussels":(bare(real("Brussels"))[:N],8),"Voynich ZL 1":(VS["ZL","1"],8),"Voynich IT 1":(VS["IT","1"],8)}
for k in(21,22,23): T[f"seam of V4135, {k}"]=(seam(v4,k),8)
for h,n in((Lh[0],"Egerton"),(Lh[1],"Scot"),(Lh[3],"Torrella"),(Lh[4],"Bacon")):
    for k in(2,3): T[f"messy {n}, damage {k}"]=(mess(h,k),4)
for e in("ZL","IT"):
    for h in("23","1"):
        for k in(31,32): T[f"seam of Voynich {e} {h}, {k}"]=(seam(VS[e,h][:N],k),4)
for f,(s,m) in T.items():
    L=lines_(s); J.fam(f,L); J.put(f,("t",0,0),L)
    for k in range(20,20+m): x,c,i=swap(L,k,2); C[f,"2",k]=c; J.put(f,("2",0,k),x)
    if "Voynich" in f:
        for e in(1,2):
            for k in range(20,24): x,c,i=swap(L,k,e,1000,3); C[f,f"far{e}",k]=c; J.put(f,(f"far{e}",0,k),x)
R=J.run(2)
for f in T:
    b=R[f,"t",0,0]; o=[]
    for nm in("2","far1","far2"):
        v=[(R[f,nm,0,k][0]-b[0])/b[1]/C[f,nm,k] for k in range(20,40) if (f,nm,k) in C]
        if v: o.append(f"{nm}: {np.mean(v):.3f} (single swaps {min(v):.3f} to {max(v):.3f}, n {len(v)}, {100*C[f,nm,20]:.1f}% changed)")
    print(f"{f:28s} "+" | ".join(o),flush=True)
# predictor clashes: bigger table (2^21 against 2^19 places)
J=Job("t7b"); S={}
for f,s in {"Voynich ZL 23":VS["ZL","23"],"V4135":nfd(cat(P4)),"Egerton":latin(Lh[0]),"Torrella":latin(Lh[3])}.items():
    for nm,x in(("true",s[:N]),("seam1",seam(s[:N],41)),("seam2",seam(s[:N],42))):
        X=lines_(x); S[f,nm]=1
        if nm=="true": J.fam(f,X)
        J.put(f,(nm,0),X)
        for z in(1,2,3): J.put(f,(nm,z),pshuf(X,100+z))
import copy
for tb in(19,21):
    j=copy.copy(J); d=J.d+f"_{tb}"; shutil.copytree(J.d,d); j.d=d; R=j.run(2,tb)
    D=lambda f,n:(np.mean([R[f,n,z][0] for z in(1,2,3)])-R[f,n,0][0])/R[f,n,0][1]
    for f in("Voynich ZL 23","V4135","Egerton","Torrella"): t=D(f,"true"); g=(D(f,"seam1")+D(f,"seam2"))/2; print(f"table 2^{tb} {f:14s} {R[f,'true',0][0]/R[f,'true',0][1]:.2f} bits a word, order {t:.3f}, seam {g:.3f} = {100*g/t:.0f}%",flush=True)
shutil.rmtree(J.d)
