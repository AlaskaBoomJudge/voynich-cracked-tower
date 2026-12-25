from lib import *
import pickle
h=sys.argv[1]; K=40; O=[]
def test(w,s):
    t=Text(w,h); r=np.random.default_rng(s); return anagrams(t,r,K),steps(t,r,K),evenness(t,r,K)
clean=[test(chain(h,100+s),s) for s in range(30)]; Z=np.array([c[1]["z"] for c in clean]); yz={n:test(w,0)[1]["zmax"] for n,w in yard(h).items()}; STRICT=max(max(yz.values()),Z.max())+.5
print(f"scribe {h}: mark {STRICT:.1f}; clean chains' highest z: median {np.median(Z.max(1)):.1f}, highest {Z.max():.1f};",{n:round(float(v),1) for n,v in yz.items()},flush=True); pickle.dump((Z,STRICT),open(f"kabbalah/tables/clean_{h}.pkl","wb"))
def tops(W,j): return [x for x,_ in Counter(parts(w)[j] for w in W if len(w)>=3).most_common(10)]
def plant(W,kind,s,R):
    out=[]; j=R.randrange(3); C=[tops(W,q) for q in range(3)]; [R.shuffle(c) for c in C]; nx={x:C[j][(i+1)%10] for i,x in enumerate(C[j])}
    if kind=="runs": tab=itertools.cycle([a+b+c for a in C[0] for b in C[1] for c in C[2]]); i=0
    if kind=="runs":
        while len(out)<len(W):
            if R.random()<s/(20-19*s): out+=[next(tab) for _ in range(20)]
            else: out.append(W[len(out)])
        return out[:len(W)]
    for w in W:
        if out and R.random()<s:
            p=list(parts(out[-1])); v=out[-1]
            if kind=="permuted" and len(set(v))>1 and len(v)>=3:
                w=v
                while w==v: w="".join(R.sample(v,len(v)))
            elif kind!="permuted" and p[j] in nx:
                q=p if kind=="step, rest copied" else list(parts(w)); q[j]=nx[p[j]]; w="".join(q)
        out.append(w)
    return out
for kind,ss in(("permuted",(.002,.005,.01)),("step, rest free",(.05,.1,.15,.2,.3)),("step, rest copied",(.02,.03,.05,.1)),("runs",(.02,.05,.1,.8,.95))):
    for s in ss:
        g=[test(plant(chain(h,200+i),kind,s,random.Random(i)),i) for i in range(10)]
        A=sum(a["z"]>=4 and a["ratio"]>=1.5*a["ctl"] for a,_,_ in g); S=sum(x["zmax"]>=STRICT for _,x,_ in g); E=sum(e["chi"]<1 or e["rep"]<.5 and e["zrep"]<=-3 for _,_,e in g)
        print(f"{kind:18s} {100*s:4.1f}%: anagrams {A:2d}/10 (pairs {np.mean([a['n'] for a,_,_ in g]):5.0f}) steps {S:2d}/10 (z {np.mean([x['zmax'] for _,x,_ in g]):5.1f}) even {E:2d}/10 (chi {np.mean([e['chi'] for _,_,e in g]):5.1f}, rep {np.mean([e['rep'] for _,_,e in g]):.2f})",flush=True)
