import sys;sys.path.insert(0,"leaf58/attack")
from lib import *
from a2 import *
wo=lambda Q,*s:flat([b for j,b in enumerate(Q) if j not in s])
for f in("ZL","IT"):
    T,O=load(f);R=runs(T);fr,bk=fl(T["f58r"]),fl(T["f58v"]);r=[w for n in O if g(n)=="H4" for w in fl(O[n])]+flat(R["H4"]);R["ring"]=[r[i:i+370] for i in range(0,len(r)-300,370)];R["herb"]=R["B2herb"]+R["B3herb"]
    for a,b in(("herb","ring"),("A1","herb")):
        A,B=R[a],R[b];t=Tg([flat(A),flat(B)],LA)
        D=np.array([[dist(x,Tg([wo(A,i),flat(B)],LA),wh) for wh in "pw"] for i,x in enumerate(A)]+[[dist(x,Tg([flat(A),wo(B,i)],LA),wh) for wh in "pw"] for i,x in enumerate(B)]);L={q:np.percentile(D,q,axis=0) for q in(90,95,100)}
        print("==",f,a,"+",b,"runs",len(D),{k:v.round(3) for k,v in L.items()})
        for nm,tr,te in(("judge front",bk,fr),("judge back",fr,bk)): print("  ",nm,[(q[1],q[2],round(float(q[3]),1),np.round(judge(te,q,t),3).tolist()) for q in fit(tr,t)[:4]])
        for q in L: z=test(fr,bk,t,L[q]); print("   limit",q,"passes",z["passes"],"X working both ways",z["anyX"])
        if f=="ZL":
            for x in("no swap","ed","ol","ar"):
                c=Counter();n=0;af=[]
                for i in range(0,7):
                    u=[mixrun(A[(i+d)%len(A)],B[(i+d)%len(B)]) for d in(0,1)];ref=[wo(A,i,(i+1)%len(A)),wo(B,i%len(B),(i+1)%len(B))];u=[boost(z,ref[0]+ref[1],.32) if x=="no swap" else plant(z,x,.32) for z in u];z=test(*u,Tg(ref,LA),L[90]);n+=1;c["passes"]+=z["passes"];c["any X both ways"]+=bool(z["anyX"]);c["picks edy or ed"]+=(z["a"][0] in("ed","edy"))+(z["b"][0] in("ed","edy"));af+=[z["front"],z["back"]]
                print("   fakes",x,n,dict(c),"after",np.median(af,0).round(3),flush=True)
