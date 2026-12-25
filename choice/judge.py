"""Joint order test, false alarms, power."""
import sys,json,glob,numpy as np,re
def L(src,job): return [o for f in sorted(glob.glob(f"choice/ord/{src}_{job}_[0-9]*.json")) for o in json.load(open(f))]
FAMS={"echo":r"echo","beat":r"beat","repeats":r"repeat","learner":r"learner","blocks":r"blocks","drift":r"drift"}
for src,base in (("ZL","null"),("IT","null"),("ZL","tastes"),("IT","tastes")):
    N=L(src,base)+(L(src,"fresh") if base=="null" and "pool" in sys.argv else []); R=L(src,"real")
    if len(N)<20 or not R: continue
    K=[k for k in N[0] if k[0]!="_"]; M=lambda o:np.array([[x[k] for k in K] for x in o],float); n=M(N); mu,sd=n.mean(0),n.std(0,ddof=1)
    c=len(n); d=(n-mu)*c/(c-1); s2=(((n-mu)**2).sum(0)-(n-mu)**2*c/(c-1))/(c-2); zn=np.abs(d/np.sqrt(s2)); zf=lambda o:np.abs((M(o)-mu)/sd)
    nodr=np.array(["drift" not in k for k in K]); 
    J=lambda z,m:z[:,m].max(1); thr=np.percentile(J(zn,nodr|True),95); zr=zf(R)[0]; sg=np.sign(M(R)[0]-mu)
    p=lambda m:(1+(J(zn,m)>=zr[m].max()).sum())/(c+1)
    print(f"\n{src} against {base}: {c} simulated books. bits per line: real {R[0]['_bits line']:.3f}, simulated {np.mean([x['_bits line'] for x in N]):.3f} ({np.std([x['_bits line'] for x in N]):.3f}); per added sign {R[0]['_bits sign']:.3f} against {np.mean([x['_bits sign'] for x in N]):.3f} ({np.std([x['_bits sign'] for x in N]):.3f}); added signs {R[0]['_n']} / {np.mean([x['_n'] for x in N]):.0f}")
    print(f"  JOINT: largest |z| {zr.max():.2f} ({K[zr.argmax()]}), 5% line {thr:.2f}, p = {p(nodr|True):.3f}; without drift p = {p(nodr):.3f}")
    for f,rx in FAMS.items(): m=np.array([bool(re.search(rx,k)) for k in K]); print(f"    {f:8s} p {p(m):.3f}  largest {sg[m][zr[m].argmax()]*zr[m].max():+.1f} {np.array(K)[m][zr[m].argmax()]}")
    ne=np.array(["echo" not in k for k in K]); print(f"  without the echo measures: p = {p(ne):.3f}")
    print("  ten largest:","; ".join(f"{K[i]} {sg[i]*zr[i]:+.1f}" for i in np.argsort(-zr)[:10]))
    for job in (("fresh","drift") if base=="null" else ()):
        o=L(src,job)
        if o: z=zf(o); a=J(z,nodr|True)>thr; print(f"  {job}: {len(o)} books, alarm {100*a.mean():.0f}% (without drift measure {100*(J(z,nodr)>np.percentile(J(zn,nodr),95)).mean():.0f}%)")
    for k in (("A","A1","B") if base=="null" else ("DA","DA1","DB")):
        for f in ("0.1","0.25","0.5","1"):
            o=L(src,f"{k}_{f}")
            if o:
                z=zf(o); tp=np.array(K)[z.argmax(1)]; u,ct=np.unique(tp,return_counts=True); print(f"  planted {k:2s} {100*float(f):3.0f}% : found {100*(J(z,nodr|True)>thr).mean():.0f}% of {len(o)}  signs {np.mean([x['_msg'] for x in o]):.0f} median z {np.median(z.max(1)):.1f} bits/sign {np.mean([x['_bits sign'] for x in o]):.2f}; mostly {u[ct.argmax()]}")
