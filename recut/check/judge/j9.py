from costlib import Job
s=open(__import__("os").path.dirname(__import__("os").path.abspath(__file__))+"/j5.py",encoding="utf-8").read().split("T={f")[0]; exec(s)
def sh(w,k): w=list(w); random.Random(k).shuffle(w); return w
T={f"{n}_7forms_words_shuffled_{k}":habit(sh(src(n),k),7,3,5000+k) for n in("dutch","egerton","german137") for k in(1,2)}
profile(T,"j9.txt")
byn=sorted(P4,key=lambda n:NR[n]); profile({"vienna_page_order":lines_(bare(cat(byn))[:21700]),"vienna_project_order":T4("Vienna_4135_Latin")},"j11.txt",nd=16,full=False)
def split(L,B=500):
    H=[[],[]]; n=0
    for l in L: H[(n//B)%2].append(l); n+=len(l)
    return H
T={f"{n}_7forms_{k}":habit(src(n),7,3,5000+k) for n in("dutch","egerton","german137") for k in(1,2)}
J=Job("j10")
for f,L in T.items():
    J.fam(f,L); H=split(L)
    for h in(0,1):
        A,B=H[h],H[1-h]; J.put(f,("t",h,0,0),B,A)
        for k in(1,2,3): J.put(f,("t",h,0,k),B,permute(A,60+k,500,K0)[0]); x=sbook(A,70+k); J.put(f,("s",h,k,0),B,x); J.put(f,("s",h,k,1),B,permute(x,80+k,500,K0)[0])
R=J.run(3)
for f in T:
    w=np.mean([R[f,"t",h,0,0][1] for h in(0,1)]); a=np.mean([np.mean([R[f,"t",h,0,k][0] for k in(1,2,3)])-R[f,"t",h,0,0][0] for h in(0,1)])/w; b=[np.mean([R[f,"s",h,k,1][0]-R[f,"s",h,k,0][0] for h in(0,1)])/w for k in(1,2,3)]
    print(f"{f:30s} true half saves {a:.3f} | its seam book saves {np.mean(b):.3f} = {100*np.mean(b)/a:.0f}% ({100*min(b)/a:.0f} to {100*max(b)/a:.0f})",flush=True)
