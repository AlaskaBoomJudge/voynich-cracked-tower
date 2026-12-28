"""plain reasons for the fit check. plain.py ZL N procs [plant]. Written before the real ZL result was seen.
Same learning and scoring as run.py; only the lines used and the swap groups change.
 base     as in run.py (swap inside page, top lines apart)
 nodraw   without lines that touch a drawing
 noend    also without the line before the paragraph's last line
 len      swap only between key words of about equal length (1-3, 4-5, 6 and more signs)
 place    swap only between lines of the same place in the paragraph (2nd, 3rd, 4th or later) and the same half of the page
 all      len, nodraw and noend together"""
import sys,json; import numpy as np
import importlib.util as u; q=u.spec_from_file_location("ls","lettersum/run.py"); X=u.module_from_spec(q); sys.modules["ls"]=X; q.loader.exec_module(X)
V=["base","nodraw","noend","len","place","all"]
def setup(ver,v):
    s,Z=X.glob(ver); L=s.L; n=len(L); s.use=dict(s.use); m=~s.end&(s.n>1)
    if v in("nodraw","all"): m&=~np.array([any("D" in y for y in x["why"]) for x in L])
    if v in("noend","all"): m&=~np.r_[s.end[1:],True]
    s.use["fit"]=m; mp=np.array([min(x["m"],3) for x in L]); last=np.bincount(s.pg,[x["mp"] for x in L]); lm=np.zeros(s.pg.max()+1); np.maximum.at(lm,s.pg,[x["mp"] for x in L]); half=np.array([x["mp"]>lm[x["pn"]]/2 for x in L])
    def rows(f,chk="fit"):
        R=X.Data.rows(s,f,"fit"); a=np.zeros(len(R["r"]),int); a[R["own"]]=R["i"]; g=[R["g"]]
        if v in("len","all"): w=np.array([len(s.F[f]["K"][r]) for r in R["r"]]); g.append(np.digitize(w,(4,6)) if f<3 else w//12)
        if v=="place": g+=[mp[a],half[a]]
        R["g"]=X.ids(zip(*g)); return R
    return s,Z,rows
def job(a):
    ver,v,b=a; s,Z,rows=setup(ver,v); rng=np.random.default_rng(5*10**6+b); o={}
    for f in range(4):
        R=rows(f); keys=R["r"][X.permg(R["g"],rng)] if b else R["r"]
        for k in range(3): z,h,p,T=X.one(s,f,k,"fit",R,keys,X.tables(s,f,k,"fit",R),rng); o[f"{k}|{f}"]=[float(z),*map(float,h)]
    return v,b,o
def pjob(a):
    v,f,k,w,seed=a; s,Z,rows=setup("ZL",v); rng=np.random.default_rng(seed); r=X.plant(s,Z,f,k,w,0.,rng)
    if r is None: return a,None
    R=rows(f); return a,float(X.one(s,f,k,"fit",R,r[1][R["r"]],X.tables(s,f,k,"fit",R),rng)[0])
if __name__=="__main__":
    ver,n,np_=sys.argv[1],int(sys.argv[2]),int(sys.argv[3])
    from multiprocessing import Pool
    with Pool(np_) as P:
        r=P.map(job,[(ver,v,b) for v in V for b in range(n+1)],chunksize=4); pl=P.map(pjob,[(v,f,k,w,900+i) for v in V for f in range(4) for k in range(3) for w in(0,1) for i in range(5)],chunksize=4) if len(sys.argv)>4 else []
    print(f"\n===== plain reasons, fit check, {ver}, {n} shuffles; z (one-column p) [halves]; planted keys found at z over the .05 mark of the best of 12, small sums and wide sums")
    for v in V:
        d={b:o for w,b,o in r if w==v}; c=list(d[0]); A=np.array([[d[b][x][0] for x in c] for b in range(n+1)]); mu,sd=A[1:].mean(0),A[1:].std(0); z=(A-mu)/sd; mx=z[1:].max(1); th=np.quantile(mx,.95); print(f"{v}: best of 12 corrected p {((mx>=z[0].max()).sum()+1)/(n+1):.3f}")
        for i,x in enumerate(c):
            k,f=map(int,x.split("|")); G=[[(y-mu[i])/sd[i]>th for a,y in pl if y is not None and a[:4]==(v,f,k,w)] for w in(0,1)]
            print(f"   {X.KINDS[k]:14s} {X.FORMS[f][:20]:20s} z {z[0,i]:+.2f} (p {((A[1:,i]>=A[0,i]).sum()+1)/(n+1):.3f}) [{d[0][x][1]:+.1f} {d[0][x][2]:+.1f}]"+(f"  planted {sum(G[0])}/{len(G[0])} {sum(G[1])}/{len(G[1])}" if pl else ""))
