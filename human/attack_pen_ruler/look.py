from lib import *
im=Image.open(D1+"f54r.jpg").convert("RGB"); g=Image.open(D1+"f53r.jpg").convert("RGB") 
a=im.crop((165,1090,615,1300)).resize((1350,630),3); b=im.crop((165,170,615,390)).resize((1350,660),3); q=z("f47r"); o=Image.new("RGB",(1350,1960)); o.paste(a,(0,0)); o.paste(b,(0,640)); t=(q["inb"]>.5); x,y=int(np.percentile(q["x"][t],2)),int(np.percentile(q["y"][t],2)); o.paste(Image.open(D1+"f47r.jpg").convert("RGB").crop((x,y,x+450,y+210)).resize((1350,630),3),(0,1310)); o.save("human/attack_pen_ruler/f54r_close.png")
F=json.load(open("human/attack_pen_ruler/main.json"))
for p in ("f54r","f47r"):
    q=z(p); t=(q["inb"]>.5)&(q["box"]>=0); r=fitw(q["th"][t]-F[p]["lt"],q["ink"][t],np.ones(t.sum()),out=True); print(p,"words: angle %.1f clear %.2f"%r[:2],"ink by direction -85..85:",np.round(r[2],2).tolist())
P=[p for p in ALL if F[p].get("text")]
for f in F.values(): f.pop("raw",None)
print("words-only outliers in label 1 plants:",sorted([(round(F[p]["text"][0]),round(F[p]["text"][1],2),p) for p in P if K(p)==("1","H")])[-10:]); print("same leaf/sheet as f54r:",[(p,I[p]["H"],round(F[p]["text"][0],1),round(F[p]["text"][1],2)) for p in P if S(p)==S("f54r")])
print("left-leaning on words only:",[p for p in P if F[p]["text"][0]<0])
