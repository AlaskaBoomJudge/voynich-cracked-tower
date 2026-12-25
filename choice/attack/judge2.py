"""Own judge: centre and spread from one part of the simulated books, alarm line from the other part, so false alarms stay honest."""
import json,os,numpy as np
D1,D2="choice/ord/","choice/attack/ord/"
def L(p): return json.load(open(p)) if os.path.exists(p) else []
def show(tag,cal,line,real,plants):
    K=[k for k in cal[0] if k[0]!="_"]; M=lambda o:np.array([[x[k] for k in K] for x in o],float); c=M(cal); mu,sd=c.mean(0),c.std(0,ddof=1); z=lambda o:(M(o)-mu)/sd
    ab=lambda o:np.abs(z(o)).max(1); t=ab(line); thr=np.percentile(t,95); r=z(real)[0]; ne=np.array(["echo" not in k for k in K])
    print(f"\n{tag}: centre {len(cal)}, line {len(line)} books; bits per line real {real[0]['_bits line']:.3f} fakes {np.mean([x['_bits line'] for x in cal+line]):.3f}; per sign {real[0]['_bits sign']:.3f} / {np.mean([x['_bits sign'] for x in cal+line]):.3f}; signs {real[0]['_n']} / {np.mean([x['_n'] for x in cal+line]):.0f}")
    print(f"  5% line {thr:.2f}; real largest |z| {np.abs(r).max():.2f} p {(1+(t>=np.abs(r).max()).sum())/(len(line)+1):.3f}; without echo {np.abs(r[ne]).max():.2f} p {(1+(np.abs(z(line))[:,ne].max(1)>=np.abs(r[ne]).max()).sum())/(len(line)+1):.3f}; top:","; ".join(f"{K[i]} {r[i]:+.1f}" for i in np.argsort(-np.abs(r))[:6]))
    for n,o in plants:
        if o: a=ab(o); zz=np.abs(z(o)); u,ct=np.unique(np.array(K)[zz.argmax(1)],return_counts=True); print(f"  {n:26s} found {100*(a>thr).mean():3.0f}% of {len(o)}, without echo {100*(zz[:,ne].max(1)>np.percentile(np.abs(z(line))[:,ne].max(1),95)).mean():3.0f}%; signs/bits carried {np.mean([x['_msg'] for x in o]):.0f}, median |z| {np.median(a):.1f}, bits/sign {np.mean([x['_bits sign'] for x in o]):.2f}, mostly {u[ct.argmax()]}")
nul=L(D1+"ZL_null_0.json"); fr=L(D1+"ZL_fresh_0.json"); real=L(D1+"ZL_real_0.json")
names=["M1_0.1","M1_0.25","M1_0.5","M1_1","M1scatter_0.25","M1scatter_0.5","M1page_1","M2_0.1","M2_0.25","M2_1","CLASS_0.25","CLASS_1","WHETHER_0.25","WHETHER_1"]
show("ZL, plain habit books",nul,fr,real,[(n,L(D2+f"ZL_{n}_0.json")) for n in names]+[("theirs "+n,L(D1+f"ZL_{n}_0.json")) for n in ("A_0.1","A1_0.1","B_1")])
t=L(D2+"ZL_tuned_1.1_0.65_0.json"); show("ZL, page favourites tuned on bits AND echo",t[:75],t[75:],real,[(n,L(D2+f"ZL_{n}_1.1_0.65_0.json")) for n in ("TM1_0.1","TM1_0.25","TM1_1","TM1page_1","TCLASS_1","TWHETHER_1")])
show("  same, halves swapped",t[75:],t[:75],real,[])
i=L(D2+"IT_tuned_1.1_0.65_0.json"); ir=L(D1+"IT_real_0.json"); show("IT, same",i[:40],i[40:],ir,[]); show("  swapped",i[40:],i[:40],ir,[])
