import sys,time,json; from core import *
name=sys.argv[1]; L=load("ZL"); N=sum(len(x["words"]) for x in L); rng=np.random.default_rng(3)
def pour(src):
    i=0;o=[]
    for x in L: n=len(x["words"]); y=dict(x); y["words"]=src[i:i+n]; y["brk"]=[0]*n; o.append(y); i+=n
    return o
if name=="spun":
    C=defaultdict(Counter); LEN=1
    for x in L:
        for w in x["words"]:
            if "?" in w: continue
            q="^^"+w+"$"
            for i in range(len(w)+1): C[x["g"],q[i:i+2]][q[i+2]]+=1
    def mk(g):
        q="^^"
        while q[-1]!="$" and len(q)<16: c=C[g,q[-2:]]; q+=rng.choice(list(c),p=np.array(list(c.values()))/sum(c.values()))
        return q[2:].rstrip("$")
    M=[dict(x,words=[mk(x["g"]) or "o" for _ in x["words"]],brk=[0]*len(x["words"])) for x in L]
elif name.startswith("fake"):
    fs={"fake_copy":["selfcopy_1","selfcopy_2"],"fake_join":["seam_ZL_1_1","seam_ZL_23_1","seam_ZL_1_2"]}[name]; M=pour([join(w) for f in fs for w in open(f"recut/texts/{f}.txt",encoding="utf8").read().split()][:N])
else:
    w=re.findall(r"[^\W\d_]+",open(f"data/raw/medieval_books/{name}.txt",encoding="utf8",errors="replace").read().lower()); s0=min(2000,len(w)-N); M=pour(w[s0:s0+N])
t=time.time(); s=Txt(M); s.lucky(60,12); T=s.score(); E=s.E(T); NE=np.array([s.E(s.R[b]) for b in range(12)])
r=dict(name=name,kinds=len(s.V),E1=(E<=1).sum(0).tolist(),E01=(E<=.1).sum(0).tolist(),min=E.min(0).tolist(),lucky=(NE<=1).sum(1).max(0).tolist(),top={KINDS[k]:[" ".join(M[i]["words"]) for i in np.argsort(E[:,k])[:2]] for k in range(7)})
print(json.dumps(r,ensure_ascii=False),flush=True)
