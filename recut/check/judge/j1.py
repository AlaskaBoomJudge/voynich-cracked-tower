from prof import *; from costlib import Job
def split(L,B=500):
    H=[[],[]]; n=0
    for l in L: H[(n//B)%2].append(l); n+=len(l)
    return H
T={}
for a in("ZL_23","IT_23","ZL_1","IT_1"):
    T["Voynich_"+a]=T4("Voynich_"+a)
    for k in(1,2,3): T[f"seam_{a}_{k}"]=sbook(T4("Voynich_"+a),900+k)
for n in("latin_herbarium_egerto","latin_torrella_imagini","Vienna_4135_Latin"): T[n]=T4(n); T["seam_"+n]=sbook(T4(n),900)
J=Job("j1")
for f,L in T.items():
    J.fam(f,L); H=split(L)
    for h in(0,1):
        A,B=H[h],H[1-h]; J.put(f,("t",h,0,0),B,A)
        for k in(1,2,3): J.put(f,("t",h,0,k),B,permute(A,60+k,500,K0)[0]); x=sbook(A,70+k); J.put(f,("s",h,k,0),B,x); J.put(f,("s",h,k,1),B,permute(x,80+k,500,K0)[0])
R=J.run(3); o=open(W+"/j1.txt","w")
for f in T:
    w=np.mean([R[f,"t",h,0,0][1] for h in(0,1)]); a=np.mean([np.mean([R[f,"t",h,0,k][0] for k in(1,2,3)])-R[f,"t",h,0,0][0] for h in(0,1)])/w; b=[np.mean([R[f,"s",h,k,1][0]-R[f,"s",h,k,0][0] for h in(0,1)])/w for k in(1,2,3)]
    s=f"{f:30s} true half saves {a:.3f} | its seam book saves {np.mean(b):.3f} = {100*np.mean(b)/a:.0f}% ({100*min(b)/a:.0f} to {100*max(b)/a:.0f})"; print(s,flush=True); o.write(s+"\n")
