"""Does the pen angle slide along Astra's lineup of the six star sheets? Rules: LINEUP_PROTOCOL.md"""
import json,re,itertools,numpy as np
F=json.load(open("human/attack_pen_ruler/main.json")); R=json.load(open("human/attack_sheet_ruler/pages.json")); C=json.load(open("human/attack_sheet_causes/feats.json"))
LINE=[(105,114),(104,115),(106,113),(107,112),(108,111),(103,116)]; PM=np.array(list(itertools.permutations(range(6))))
gap=lambda a,b:(a-b+90)%180-90
def cm(v): z=np.exp(2j*np.radians(np.array(v))).mean(); return np.degrees(np.angle(z))/2%180
def leaves(V,circ,side="rv"):
    a=cm if circ else np.mean; o=[]
    for s in LINE:
        for f in s:
            v=[V[f"f{f}{x}"] for x in side if f"f{f}{x}" in V]; o.append(a(v) if v else np.nan)
    return np.array(o).reshape(6,2)
def sheets(M,circ): return np.array([(cm if circ else np.mean)(r[np.isfinite(r)]) if np.isfinite(r).any() else np.nan for r in M])
def test(x,pos=np.arange(6.)):
    """|r| with place against all orders; also sum of steps"""
    n=len(x); P=np.array(list(itertools.permutations(range(n)))); X=x[P]; X=(X-X.mean(1,keepdims=True))/x.std(); q=(pos-pos.mean())/pos.std(); r=(X@q)/n; r0=((x-x.mean())/x.std()@q)/n
    st=np.abs(np.diff(x[P],axis=1)).sum(1); s0=np.abs(np.diff(x)).sum(); return r0,np.mean(np.abs(r)>=abs(r0)-1e-9),s0,np.mean(st<=s0+1e-9)
A=lambda c=1.25:{p:x["text"][0] for p,x in F.items() if x.get("text") and x["text"][1]>=c}
B=lambda c=.26:{p:x["edge"] for p,x in R.items() if x["edge_s"]>=c}
TODAY=np.array([2,1,3,4,5,0.]) # place of each lineup sheet in today's stack, outside first
def show(t,V,circ=True,side="rv"):
    M=leaves(V,circ,side); x=sheets(M,circ)
    if np.isnan(x).any(): print(f"{t:34s} sheet missing",np.round(x,1)); return
    r,p,s,ps=test(x); r2,p2,_,_=test(x,TODAY); i=np.arange(5); r3,p3,_,_=test(x[:5],i*1.)
    print(f"{t:34s} {' '.join('%7.2f'%v for v in x)} | lineup r {r:+.2f} p {p:.3f} | steps {s:.1f} p {ps:.3f} | today's stack r {r2:+.2f} p {p2:.3f} | without 103/116 r {r3:+.2f} p {p3:.3f}")
if __name__=="__main__":
    print("sheets in lineup order:",LINE)
    print("leaves, ruler 1:",leaves(A(),True).round(1).tolist()); print("leaves, ruler 2:",leaves(B(),True).round(1).tolist())
    print("pages, ruler 1:",{f"f{f}{s}":(round(F[f"f{f}{s}"]["text"][0],1),round(F[f"f{f}{s}"]["text"][1],2)) for l in LINE for f in l for s in "rv" if f"f{f}{s}" in F and F[f"f{f}{s}"].get("text")})
    show("MAIN ruler 1",A()); show("SECOND ruler",B()); show("ruler 1, every page",A(0)); show("ruler 2, every page",B(0)); show("ruler 1, clearer 1.4",A(1.4))
    show("ruler 1 fronts",A(0),side="r"); show("ruler 1 backs",A(0),side="v"); show("ruler 1, equal letters",{p:x["bal"][0] for p,x in C.items() if x.get("bal")}); show("made-up page, same words",{p:x["fake"][0] for p,x in C.items() if x.get("fake")})
    print("other measures")
    for t,V in (("thick against thin",{p:np.log(x["text"][1]) for p,x in F.items() if x.get("text")}),("ink darkness",{p:x["dk"] for p,x in F.items() if "dk" in x}),("stroke width",{p:x["ink"] for p,x in F.items() if "ink" in x}),("writing height",{p:x["H"] for p,x in F.items() if "H" in x}),("letter slant",{p:x["slant"] for p,x in C.items()}),("word width",{p:x["ww"] for p,x in C.items()}),("photo sharpness",{p:x["sharp"] for p,x in F.items() if "sharp" in x}),("skin color",{p:x["rb"] for p,x in C.items()}),("skin brightness",{p:x["br"] for p,x in C.items()})): show(t,V,False)
    g=np.random.default_rng(3); M=leaves(A(),True); d=gap(M[:,0],M[:,1]); d=d[np.isfinite(d)]; sl=np.sqrt(np.mean(d**2)/2); print(f"noise of one leaf {sl:.2f} deg")
    print("planted slide, share passing p<=.05 (with extra sheet wobble 0 / 1.5 / 3 deg)")
    q=np.arange(6)/5
    for D in (0,2,4,6,8,10): print(f"  {D:2d} deg end to end:",*[f"{np.mean([test(D*q+g.normal(0,np.hypot(sl/2**.5,w),6))[1]<=.05 for _ in range(1000)]):.2f}" for w in (0,1.5,3)])
