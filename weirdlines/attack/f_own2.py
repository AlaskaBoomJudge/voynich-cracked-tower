from own import *
for f in("ZL","IT"):
    L=load(f); ids=[x["id"] for x in L]; s=Bk(L,"S3"); rng=np.random.default_rng(5); T=s.crowd(np.arange(s.N+1)); M=np.array([s.crowd(s.perm(rng)).max() for _ in range(300)])
    print(f,"S3 fixed, crowding:",[(ids[i],round(float(np.mean(M>=T[i]-1e-6)),3)) for i in np.argsort(-T)[:5]],"f102r2.3",np.mean(M>=T[ids.index("f102r2.3")]-1e-6))
    for nul in("S1","S2"):
        s=Bk(L,nul); s.home_setup(); q=np.array([x["g"][0]=="3" and x["g"][2]=="S" for x in L]); H=s.home(np.arange(s.N+1)); i=ids.index("f114r.14"); M=np.array([s.home(s.perm(rng))[q].max() for _ in range(500)])
        print("  ",nul,"wrong home inside star pages: rank of f114r.14",(H[q]>H[i]).sum()+1,"share of lucky star sections with any such line",np.mean(M>=H[i]-1e-6),flush=True)
    if f=="ZL":
        s=Bk(L,"S1"); MR=np.array([s.repeats(s.perm(rng)).max() for _ in range(300)]); MC=np.array([s.crowd(s.perm(rng)).max() for _ in range(300)])
        c=[k for k,x in enumerate(L) if not x["top"] and 8<=len(x["w"])<=12 and "?" not in "".join(x["w"])]
        for kind in("five","an"):
            A=[dict(x,w=list(x["w"])) for x in L]; ix=rng.choice(c,40,replace=False)
            for k in ix:
                w=A[k]["w"]; p=rng.choice(len(w),5 if kind=="five" else 4,replace=False)
                for a in p: w[a]="okaiin" if kind=="five" else (w[a][:-2] if len(w[a])>3 else w[a][:1])+"an"
            # score each against the untouched book's luck; plant one tenth at a time to keep the page rates honest
            hit=[]
            for z in range(0,40,4):
                B=[A[k] if k in ix[z:z+4] else L[k] for k in range(len(L))]; b=Bk(B,"S1"); I=np.arange(b.N+1); T=b.repeats(I) if kind=="five" else b.crowd(I); m=MR if kind=="five" else MC; hit+=[np.mean(m>=T[k]) for k in ix[z:z+4]]
            print("known answer",kind,": found (share 0.10 or lower)",np.mean(np.array(hit)<=.1),"at 0.63 or lower (about once per book)",np.mean(np.array(hit)<=.63),flush=True)
