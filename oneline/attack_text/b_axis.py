from base import *
g=np.random.default_rng(9)
for src in ("ZL","IT"):
    U,V,raw=build(src); X=sq([u["c"] for u in U]); G=np.array([u["g"] for u in U]); lab=np.array([u["L"] for u in U]); two=np.array([len(u["cl"])==2 and min(c.sum() for c in u["cl"])>120 for u in U])
    LV=np.array([[sq(c) for c in (u["cl"] if len(u["cl"])==2 else u["cl"]*2)] for u in U]); print("=====",src)
    Gs=["1A-plants","2B-bathing","2B-plants","3B-stars"]; mean=lambda m:X[m].mean(0)
    ce=lambda Y:Y-Y.mean(0)
    def lr(d,h): j=(G==h)&two; return r2(LV[j,0]@d,LV[j,1]@d)
    def pooled(dd): # dd: group -> axis
        a=[];b=[]
        for h,d in dd.items():
            j=(G==h)&two; d=unit(d); a+=list(ce(LV[j,0]@d)); b+=list(ce(LV[j,1]@d))
        return r2(a,b)
    held={h:mean((lab=="B")&(G!=h))-mean((lab=="A")&(G!=h)) for h in Gs}; pax=mean(G=="2B-bathing")-mean(G=="1A-plants")
    # reliable part of spread: covariance between the two leaves
    first={}
    for h in Gs:
        j=(G==h)&two; a,b=ce(LV[j,0]),ce(LV[j,1]); n=j.sum(); tr=(a*b).sum(); d=unit(held[h]); on=(a@d)@(b@d); p=unit(pax); on2=(a@p)@(b@p)
        Y=ce(X[G==h]); s,vt=np.linalg.svd(Y,full_matrices=False)[1:]; first[h]=vt[0]; c=abs(vt[0]@d); rc=[abs(unit(g.normal(size=len(Y))@Y)@d) for _ in range(3000)]
        # held-out first direction: made without the sheet
        jj=np.where(j)[0]; q=[]
        for i in jj:
            m=(G==h); m[i]=0; v=np.linalg.svd(ce(X[m]),full_matrices=False)[2][0]; v*=np.sign(v@vt[0]); q.append((LV[i,0]@v,LV[i,1]@v))
        q=np.array(q); iso=[lr(unit(g.normal(size=len(V))),h) for _ in range(1000)]; 
        ot=np.where(G!=h)[0]; con=[]
        while len(con)<1000:
            x,y=g.choice(ot,2,replace=False)
            con.append(lr(unit(X[x]-X[y]),h))
        same=[]; B=np.where((lab=="B")&(G!=h))[0]; AA=np.where((lab=="A")&(G!=h))[0]
        for _ in range(500):
            for S in (B,AA):
                x,y=g.choice(S,2,replace=False) if len(S)>1 else (0,1); same.append(lr(unit(X[x]-X[y]),h))
        R=lr(d,h)
        print(f"{h:11s} n {n:2d} leaf r on A-B line made without this group {R:+.2f} (author's line {lr(p,h):+.2f}); own first direction {r2(q[:,0],q[:,1]):+.2f}; random axis median {np.median(iso):+.2f}, as good {np.mean(np.array(iso)>=R):.3f}; difference of two sheets elsewhere {np.median(con):+.2f}, as good {np.mean(np.array(con)>=R):.3f}; two sheets of the SAME style elsewhere {np.median(same):+.2f}, as good {np.mean(np.array(same)>=R):.3f}")
        print(f"            cos(own first direction, A-B line) {c:.2f}, random mix of own spread {np.median(rc):.2f} (95% {np.quantile(rc,.95):.2f}); part of the leaf-shared spread that lies on the line {on/tr:.2f} (author's line {on2/tr:.2f}); first direction holds {s[0]**2/sum(s**2):.2f} of own spread")
    print("pooled leaf r: author's line %.2f, line made without the group %.2f"%(pooled({h:pax for h in Gs}),pooled(held)))
    iso=[pooled({h:v for h in Gs}) for v in g.normal(size=(2000,len(V)))]; print("   random axes: median %.2f, 95%% %.2f, as good as the line %.4f"%(np.median(iso),np.quantile(iso,.95),np.mean(np.array(iso)>=pooled(held))))
    print("cos between own first directions:"," ".join(f"{a}/{b} {abs(first[a]@first[b]):.2f}" for i,a in enumerate(Gs) for b in Gs[i+1:]))
    # topic-matched line: A plants to B plants, half of A plants makes it, the other half is tested
    A=np.where((G=="1A-plants")&two)[0]; q=[]
    for _ in range(300):
        s=g.permutation(A); d=unit(mean((lab=="B")&np.array([u["I"]=="H" for u in U]))-X[s[:len(s)//2]].mean(0)); t=s[len(s)//2:]; q.append(r2(LV[t,0]@d,LV[t,1]@d))
    print("A plants, line made of plants only, split in halves: leaf r %.2f"%np.median(q))
    # is the leaf agreement about the sheet or about the quire?
    d=unit(held["1A-plants"]); late=np.array([u["Q"] in "GOQ" for u in U]); 
    for t,m in (("all",A),("quires A-F",np.array([i for i in A if not late[i]]))):
        x,y=LV[m,0]@d,LV[m,1]@d; Q=np.array([U[i]["Q"] for i in m]); r=r2(x,y); z=[]; w=[]
        for _ in range(4000):
            p=np.arange(len(m)); 
            for h in set(Q): j=np.where(Q==h)[0]; p[j]=g.permutation(j)
            z.append(r2(x[p],y)); w.append(r2(g.permutation(x),y))
        print(f"A plants {t}: leaf r {r:+.2f} n {len(m)} p {np.mean(np.array(w)>=r):.4f}; partner leaf swapped inside the quire {np.mean(z):+.2f}, p {np.mean(np.array(z)>=r):.3f}")
