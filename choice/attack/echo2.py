"""Own check of the page echo: are signs on one page more alike than lines shuffled between pages of the same kind? Pairs 2+ lines apart. No fitted model."""
from lib import *
from fit import prep,state
rng=np.random.default_rng(3)
for src in ("ZL","IT"):
    Q,mid,al=prep(src); med=defaultdict(list); [med[l["pg"]].append(sum(map(len,l["w"]))) for l in Q]; ln=defaultdict(int)
    for l in Q: l["i"]=ln[l["pg"]]; ln[l["pg"]]+=1; l["short"]=bool(l["up"]) and sum(map(len,l["up"]["w"]))<.75*np.median(med[l["pg"]]); l["hidden"]=l["short"] or (l["up"] and l["up"]["last"])
    n=[l for l in Q if not l["first"]]; sh=[l for l in n if l["short"]]; f=lambda q,s:100*np.mean([l["w"][0][0] in s for l in q])
    print(f"\n{src}: ordinary lines under a short line {len(sh)}: start with p or t {f(sh,'pt'):.0f}% against {f([l for l in n if not l['short']],'pt'):.0f}% elsewhere")
    for rule in ("clean","strict"):
        T=[]
        for l in Q:
            w=l["w"][0]
            if l["first"] or len(w)<2 or "?" in w[:3] or (rule=="clean" and not core(w)): continue
            s=state(l,rule,mid,al); T.append((l["pg"],l["i"],s,(w if s=="-" else w[1:])[0],l["H"]+l["I"]+l["L"],l["hidden"],l["sheet"]))
        def test(T,signs,byrest=True,unit=0):
            pid={p:i for i,p in enumerate(sorted({t[unit] for t in T}))}; pg=np.array([pid[t[unit]] for t in T]); li=np.array([t[1] for t in T]); st=np.array([t[2] for t in T]); key=np.array([t[4]+(t[3] if byrest else "") for t in T]); gr=[np.flatnonzero(key==k) for k in np.unique(key)]
            a,b=np.triu_indices(len(T),1); m=pg[a]==pg[b]; a,b=a[m],b[m]; far=np.abs(li[a]-li[b])>1; a,b=a[far],b[far]
            S=lambda s:np.array([((s[a]==x)&(s[b]==x)).sum() for x in signs]); ob=S(st); R=[]
            for _ in range(1000):
                s=st.copy()
                for g in gr: s[g]=st[rng.permutation(g)]
                R.append(S(s))
            R=np.array(R); tot=lambda v:v.sum(-1); return f"{ob.sum()} pairs against {R.sum(1).mean():.0f}, z {(ob.sum()-R.sum(1).mean())/R.sum(1).std():+.1f}, p {(1+(R.sum(1)>=ob.sum()).sum())/1001:.3f} | "+" ".join(f"{x} {(ob[i]-R[:,i].mean())/max(R[:,i].std(),.1):+.1f}" for i,x in enumerate(signs))
        print(f" {rule} ({len(T)}): all signs     ",test(T,A)); print("   without f75r f58v f83r     ",test([t for t in T if t[0] not in("f75r","f58v","f83r")],A)); print("   without lines under a short line",test([t for t in T if not t[5]],A))
        print("   both left out, no p or t       ",test([t for t in T if not t[5] and t[0] not in("f75r","f58v","f83r") and t[2] not in "pt"],"ydso"))
        for h in "123": print(f"   scribe {h}",test([t for t in T if t[4][0]==h],A))
