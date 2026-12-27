"""One row per sheet (sorted), one column per letter: surprise of that letter on that sheet against its own usual level."""
import sys,re; sys.path.insert(0,"tinyai"); from map import *
D=sorted(json.load(open("oneline/sheets.json")),key=lambda u:u["an"]); T=defaultdict(list); tot={}
for u in D:
    al=[]
    for p in u["pages"]:
        for i,q,w,b in R.get(p,[]):
            for c,v in zip(w,b): T[u["k"],c].append(v); al.append(v)
    tot[u["k"]]=np.mean(al)
n=Counter(); [n.update({c:len(v)}) for (k,c),v in T.items()]
LT=[c for c in "oaeyiCSdlrsnmktpfqTKPF" if n[c]>=250]
# usual level: mean over sheets with enough of it, A and B counted equally
def use(k,c): return len(T.get((k,c),[]))>=10
val={}
for c in LT:
    g=defaultdict(list)
    for u in D:
        if use(u["k"],c): g[u["g"][0]].append(np.mean(T[u["k"],c]))
    base=np.mean([np.mean(v) for v in g.values()])
    for u in D:
        if use(u["k"],c): val[u["k"],c]=np.log2(np.mean(T[u["k"],c])/base)
    print(f"{c.translate(UN):4s} n {n[c]:6d}  usual {base:.2f} bits  A {np.mean(g['A']):.2f}  B {np.mean(g['B']):.2f}")
def dv(v,s=1.):
    t=max(-1,min(1,v/s)); a=(240,239,236); b=(235,104,52) if t>0 else (42,120,214); t=abs(t)**.8; return tuple(int(x+(y-x)*t) for x,y in zip(a,b))
cw,ch=64,40; x0=250; y0=400; W=x0+(len(LT)+2)*cw+60; H=y0+len(D)*ch+60+300; im=Image.new("RGB",(W,H),bg); d=ImageDraw.Draw(im)
d.text((40,24),"Which letters surprise the tiny AI, sheet by sheet",font=F(54,1),fill=ink)
for k,t in enumerate(("One row = one folded sheet, sorted by spelling. One column = one letter.","Color compares a letter with its own usual level, so rare letters aren't orange just for being rare.")): d.text((40,102+k*44),t,font=F(33),fill=mut)
for i in range(420): d.line((430+i,214,430+i,244),fill=dv(i/210-1))
d.text((416,229),"easier than usual",font=F(30),fill=ink,anchor="rm"); d.text((866,229),"more surprising than usual",font=F(30),fill=ink,anchor="lm")
d.text((x0+cw/2,y0-14),"ALL",font=F(30,1),fill=ink,anchor="mb")
for i,c in enumerate(LT): d.text((x0+(i+1.5)*cw+cw/2,y0-14),c.translate(UN),font=F(32,1),fill=ink,anchor="mb")
mt=np.mean([np.mean([tot[u["k"]] for u in D if u["g"][0]==s]) for s in "AB"]); y=y0; prev="A"; tops={"A":y0}
for u in D:
    if u["g"][0]!=prev: y+=36; prev=u["g"][0]; tops[prev]=y
    k=u["k"]; d.text((x0-14,y+ch/2),"f"+"/".join(map(str,u["fol"])),font=F(25),fill=mut,anchor="rm")
    d.rectangle((x0,y,x0+cw-3,y+ch-3),fill=dv(np.log2(tot[k]/mt),.4))
    for i,c in enumerate(LT):
        a=x0+(i+1.5)*cw
        if (k,c) in val: d.rectangle((a,y,a+cw-3,y+ch-3),fill=dv(val[k,c]))
        else: d.text((a+cw/2-1,y+ch/2),"·",font=F(28),fill=(190,190,187),anchor="mm")
    y+=ch
for s,t in tops.items(): d.text((40,t),"STYLE\n   "+s,font=F(34,1),fill=(200,70,130) if s=="A" else (40,140,70))
for k,t in enumerate(("Dot = fewer than 10 of that letter on the sheet. ALL uses a stronger color scale.","Letters are standard EVA names for the signs, not sounds.","Sorted by likeness, not by date.")): d.text((40,y+26+k*42),t,font=F(29),fill=mut)
im=im.crop((0,0,W,y+170)); im.save("surprise_sorted/letters_by_sheet.png"); print(im.size)
print("ALL highest",sorted(((round(tot[u['k']],2),u['k'],u['fol']) for u in D),reverse=True)[:6]); print("ALL lowest",sorted((round(tot[u['k']],2),u['k'],u['fol']) for u in D)[:6])
