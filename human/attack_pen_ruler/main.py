from lib import *
T={}; F={}
for p in ALL:
    q=z(p); t=(q["inb"]>.5)&(q["box"]>=0); T[p]=t; full=fitw(q["th"]-q["tilt"],q["ink"],np.ones(len(t))); e=gap(full[0],R0[p]["angle"]); abs(e)>.5 and print("copy differs from pages.json",p,full,R0[p]["angle"],R0[p]["contrast"])
    dr=~t; F[p]=dict(full=full,nt=int(t.sum()),share=float(dr.mean()))
    if t.sum()<1500: continue
    l=lt(q["x"][t],q["y"][t]); F[p]["lt"]=l; o=np.ones(len(t)); F[p]["text_oldtilt"]=fitw(q["th"][t]-q["tilt"],q["ink"][t],o[t]); F[p]["text"]=fitw(q["th"][t]-l,q["ink"][t],o[t]); F[p]["raw"]=fitw(q["th"][t],q["ink"][t],o[t])
    F[p]["draw"]=fitw(q["th"][dr]-l,q["ink"][dr],o[dr]) if dr.sum()>1500 else None
    my=np.median(q["y"][t]); mo=np.median(q["y"]); h=[]
    for s in (q["y"]<my,q["y"]>=my):
        s=s&t; ls=lt(q["x"][s],q["y"][s]); f=fitw(q["th"][s],q["ink"][s],o[s],8); h.append((f and f[0],ls,float(np.median(q["dk"][s])),float(np.median(q["sharp"][s])),f and f[1]))
    F[p]["half"]=h; F[p].update(sharp=float(np.median(q["sharp"][t])),dk=float(np.median(q["dk"][t])),H=float(np.percentile(q["H"][t],50)),ink=float(np.median(q["ink"][t])))
json.dump(F,open("human/attack_pen_ruler/main.json","w"),default=float)
print("share of measured stroke points NOT in words:"); 
for n,k in GR.items(): v=[F[p]["share"] for p in ALL if K(p)==k]; print("  ",n,"median %.2f, max %.2f"%(np.median(v),max(v)),"pages over a third:",sum(x>1/3 for x in v),"of",len(v))
print("f54r",{k:F["f54r"][k] for k in ("full","text_oldtilt","text","draw","share","lt")},z("f54r")["tilt"])
P=[p for p in ALL if F[p].get("text")]; d=np.array([gap(F[p]["full"][0],F[p]["text"][0]) for p in P if F[p]["full"][1]>=1.25]); print("published minus text-only angle: median |gap| %.1f, over 5 deg %d, over 10 deg %d of %d"%(np.median(abs(d)),(abs(d)>5).sum(),(abs(d)>10).sum(),len(d)))
print("tilt, all marks vs text only: |gap| median %.1f, over 1 deg on %d of %d pages, worst"%(np.median([abs(F[p]["lt"]-z(p)["tilt"]) for p in P]),sum(abs(F[p]["lt"]-z(p)["tilt"])>1 for p in P),len(P)),sorted([(round(float(F[p]["lt"]-z(p)["tilt"]),1),p) for p in P],key=lambda a:-abs(a[0]))[:8])
v=[p for p in P if F[p]["draw"] and F[p]["draw"][1]>=1.25 and F[p]["text"][1]>=1.25]; g1=[p for p in v if K(p)==("1","H")]; print("drawing strokes angle, label 1 plants %.1f vs text %.1f (%d pages)"%(cm([F[p]["draw"][0] for p in g1]),cm([F[p]["text"][0] for p in g1]),len(g1)))
for lim in (1.0,1.25,1.4):
    table({p:F[p]["full"][0] for p in ALL if F[p]["full"][1]>=lim},f"AS PUBLISHED, clear >= {lim}")
    table({p:F[p]["text"][0] for p in P if F[p]["text"][1]>=lim},f"WORDS ONLY, tilt from words, clear >= {lim}")
table({p:F[p]["raw"][0] for p in P if F[p]["text"][1]>=1.25},"WORDS ONLY, no tilt correction at all")
print("\nCONTRAST words only (median page)"); [print("  ",n,"published %.2f words %.2f"%(np.median([F[p]["full"][1] for p in ALL if K(p)==k]),np.median([F[p]["text"][1] for p in P if K(p)==k])),"darkness %.2f sharp %.3f blob height %.0f ink width %.2f"%tuple(np.median([F[p][c] for p in P if K(p)==k]) for c in ("dk","sharp","H","ink"))) for n,k in GR.items()]
print("\nTOP minus BOTTOM (steeper = more positive bottom)")
for nm,fl in (("all",lambda p:1),*[(n,(lambda k:lambda p:K(p)==k)(k)) for n,k in GR.items()]):
    q=[p for p in P if fl(p) and F[p]["text"][1]>=1.25 and F[p]["half"][0][0] is not None and F[p]["half"][1][0] is not None and F[p]["half"][0][4]>=1.1 and F[p]["half"][1][4]>=1.1]
    h={p:F[p]["half"] for p in q}; ra=lambda q:cm([gap(h[p][1][0],h[p][0][0]) for p in q]); ti=lambda q:np.mean([h[p][1][1]-h[p][0][1] for p in q]); co=lambda q:cm([gap(h[p][1][0]-h[p][1][1],h[p][0][0]-h[p][0][1]) for p in q])
    print(f"  {nm:11s} {len(q)} pages; bottom-top: same tilt both halves {ra(q):+.1f} {ci(boots(q,ra))} | line tilt itself {ti(q):+.1f} {ci(boots(q,ti))} | own tilt taken off {co(q):+.1f} {ci(boots(q,co))} | darkness {np.mean([h[p][1][2]-h[p][0][2] for p in q]):+.3f} contrast {np.mean([h[p][1][4]-h[p][0][4] for p in q]):+.3f} sharp {np.mean([h[p][1][3]-h[p][0][3] for p in q]):+.4f}")
