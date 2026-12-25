"""All fresh matches side by side, full tests and without the table tests"""
from lib import *
if __name__=="__main__":
    tab=set(ONE); nt=[[ALL.index(k) for k in TESTS[i] if k not in tab] for i in range(1,8)]; full=KI; av={}
    for f,lab in (("zl.pkl","ZL, fresh seeds"),("it.pkl","IT2a reading"),("splits.pkl","sheets dealt at random (H plants, S stars)"),("new.pkl","other pages: C1 scribe 2 bathing, D1 scribe 2 plants")):
        if not (A/f).exists(): print(lab,"missing"); continue
        d=pickle.load(open(A/f,"rb")); rs=list(d["R"]); print("\n##",lab); tot=defaultdict(list)
        for r in rs:
            o=[]
            for n in C1:
                P=totals(d["M"][n,r],d["R"][r]).mean(0); a=100*np.mean([P[i].mean() for i in full]); b=100*np.mean([P[i].mean() for i in nt]); one_=[100*np.mean([p[i].mean() for i in full]) for p in totals(d["M"][n,r],d["R"][r])]; tot[n].append((a,b)); o.append(f"{n[:19]} {a:.1f} (sd of a text {np.std(one_,ddof=1):.1f}) no tables {b:.1f}")
            print(r,"; ".join(o))
        print("AVERAGE",{n[:22]:tuple(np.round(np.mean(v,axis=0),1).tolist()) for n,v in tot.items()},"(all tests, without table tests)")
        c=[max(np.mean(d["Cp"][n,r],axis=0)[1] for r in rs) for n in C1]; print("copied runs of 4, worst",round(max(c),2))
