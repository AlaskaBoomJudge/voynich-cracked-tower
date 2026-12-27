"""Do the two leaves of one folded sheet share a pen angle? Words only (measured by the attack_pen_ruler helper). Idea came from the attack_pen_stats helper."""
import json,re,numpy as np; from collections import defaultdict
F=json.load(open("human/attack_pen_ruler/main.json")); I={}
for r in open("data/raw/zl/ZL3b-n.txt",encoding="utf8",errors="replace"):
    m=re.match(r"^<(f\d+[rv]\d?)>\s*<!(.*?)>",r)
    if m: I[m[1]]=dict(re.findall(r"\$([A-Z])=(\w)",m[2]))
g=np.random.default_rng(1); gap=lambda a,b:(a-b+90)%180-90; S=lambda p:(I[p]["Q"],I[p].get("B")); fo=lambda p:int(re.match(r"f(\d+)",p)[1])
def cm(v): z=np.exp(2j*np.radians(np.array(v))).mean(); return np.degrees(np.angle(z))/2
def run(tag,val,lim=1.25,keep=lambda p:True,side=None,circ=True,show=True):
    P=[p for p in F if p in I and F[p].get("text") and F[p]["text"][1]>=lim and I[p].get("B") and I[p].get("H") and keep(p) and (side is None or re.search(side+r"\d?$",p))]
    L=defaultdict(list); [L[S(p),fo(p),I[p]["H"]].append(val(p)) for p in P]; av=(cm if circ else np.mean); L={k:av(v) for k,v in L.items()}; ks=list(L); df=(lambda a,b:abs(gap(a,b))) if circ else (lambda a,b:abs(a-b))
    G=defaultdict(list); [G[k[0][0],k[2]].append(k) for k in ks]
    def stat(lab):
        s=[];o=[]
        for q in G.values():
            for i,a in enumerate(q):
                for b in q[i+1:]: (s if lab[a]==lab[b] else o).append(df(L[a],L[b]))
        return s,o
    s,o=stat({k:k[0] for k in ks}); 
    if len(s)<5: print(tag,"too few"); return
    z=[]
    for _ in range(4000):
        l={}
        for q in G.values():
            for a,j in zip(q,g.permutation(len(q))): l[a]=q[j][0]
        a,b=stat(l); z.append(np.mean(b)-np.mean(a))
    d=np.mean(o)-np.mean(s); near=[df(L[a],L[b]) for q in G.values() for a in q for b in q if b[1]==a[1]+1 and a[0]!=b[0]]
    print(f"{tag:46s} same sheet {np.mean(s):.2f} ({len(s)} pairs) | other sheets, same quire and label {np.mean(o):.2f} | next leaf, other sheet {np.mean(near):.2f} | gap {d:+.2f}, shuffled p {np.mean(np.array(z)>=d):.4f}",flush=True)
a=lambda p:F[p]["text"][0]
mid={}
for p in F:
    if p in I and I[p].get("B"): mid.setdefault(S(p),set()).add(fo(p))
inner=lambda p:(lambda f:len(f)==2 and max(f)-min(f)==1)(mid[S(p)])
run("angle, words only",a); run("  clearer pages (1.4)",a,1.4); run("  every page (1.0)",a,1.0); run("  without middle sheets",a,keep=lambda p:not inner(p)); run("  fronts only",a,side="r"); run("  backs only",a,side="v")
for h in "123": run("  label "+h,a,keep=lambda p:I[p]["H"]==h)
run("  before taking off line tilt",lambda p:F[p]["raw"][0]); run("line tilt itself",lambda p:F[p]["lt"],circ=False)
run("thick against thin",lambda p:np.log(F[p]["text"][1]),1.0,circ=False); run("ink darkness",lambda p:F[p]["dk"],1.0,circ=False); run("stroke width",lambda p:F[p]["ink"],1.0,circ=False); run("writing height",lambda p:F[p]["H"],1.0,circ=False); run("photo sharpness",lambda p:F[p]["sharp"],1.0,circ=False)
