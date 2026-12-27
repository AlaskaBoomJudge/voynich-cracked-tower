"""The page-against-page map with the sheets sorted by spelling (oneline/sheets.json)."""
import sys,json; sys.path.insert(0,"pixels"); sys.argv=["x"]
s=open("pixels/page_map_labelled.py",encoding="utf8").read(); exec(s.split("S=[(")[0])
D=sorted(json.load(open("oneline/sheets.json")),key=lambda u:u["an"]); pk=lambda p:[int(re.match(r"f(\d+)",p)[1]),p]
O=[];sg=[]
for u in D:
    for p in sorted(u["pages"],key=pk):
        if p in N: O.append(N.index(p)); sg.append(u["g"])
M=M[np.ix_(O,O)]; m=len(M); NN=[N[i] for i in O]; L=[(meta.get(n) or {}).get("L") for n in NN]; H=[(meta.get(n) or {}).get("H") for n in NN]; print(m,"of",len(N),"pages")
Ft=lambda n,b=0:ImageFont.truetype("C:/Windows/Fonts/"+("seguisb.ttf" if b else "segoeui.ttf"),n); k=6; P=m*k; x0,y0=90,300; W=x0+P+50
im=Image.new("RGB",(W,y0+P+560),(17,17,20)); d=ImageDraw.Draw(im); d.text((44,30),"Same map, sheets sorted by spelling",font=Ft(56,1),fill="white"); d.text((44,108),"Each tiny square compares two pages. Bright = spelled alike.",font=Ft(36),fill=(200,200,208))
im.paste(Image.fromarray(np.array([[ramp((v+.45)/1.2,FIRE) for v in r] for r in M],np.uint8)).resize((P,P),0),(x0,y0))
CA,CB=(238,107,166),(80,200,100); PC={"plants":(120,170,250),"jars":(250,190,70),"stars":(170,120,240),"bathing":(90,215,210),"other":(95,95,102)}
for i in range(m):
    a,b=x0+i*k,y0+i*k; c=CA if sg[i][0]=="A" else CB; q=PC[sg[i][2:].split()[0]]
    d.rectangle((a,y0-26,a+k-1,y0-6),fill=c); d.rectangle((x0-26,b,x0-6,b+k-1),fill=c); d.rectangle((a,y0-50,a+k-1,y0-30),fill=q); d.rectangle((x0-50,b,x0-30,b+k-1),fill=q)
e=next(i for i in range(m) if sg[i][0]=="B")
for u in range(0,P,16): d.line((x0+e*k,y0+u,x0+e*k,y0+u+7),fill="white",width=2); d.line((x0+u,y0+e*k,x0+u+7,y0+e*k),fill="white",width=2)
d.text((x0+e*k/2,y0-62),"STYLE A",font=Ft(36,1),fill="white",anchor="mb"); d.text((x0+(e+m)/2*k,y0-62),"STYLE B",font=Ft(36,1),fill="white",anchor="mb")
y=y0+P+36
def key(t,it,y):
    d.text((44,y),t,font=Ft(34,1),fill="white"); x=300
    for q,s_ in it: d.rectangle((x,y+8,x+30,y+38),fill=q); d.text((x+42,y),s_,font=Ft(34),fill=(215,215,222)); x+=78+d.textlength(s_,font=Ft(34))
key("Inner strip",[(CA,"style A"),(CB,"style B")],y); key("Outer strip",[(PC[q],q) for q in ("plants","jars","stars","bathing","other")],y+58)
d.text((44,y+126),"Brightness",font=Ft(34,1),fill="white")
for u in range(500): d.line((390+u,y+132,390+u,y+164),fill=tuple(int(q) for q in ramp(u/500,FIRE)))
d.text((300,y+126),"unlike",font=Ft(30),fill=(200,200,208)); d.text((902,y+126),"alike",font=Ft(30),fill=(200,200,208))
for j,t in enumerate((f"{m} pages on 47 sheets. Zodiac, circle and label pages and short sheets are left out.","The sheets were sorted by spelling, so bright blocks are expected.","This shows which pages are alike, not when they were written.","github.com/AlaskaBoomJudge/voynich-cracked-tower")): d.text((44,y+210+j*46),t,font=Ft(29),fill=(160,160,170))
im.save("oneline/page_map_sorted.png"); print(im.size)
off=lambda a,b:np.mean([M[i,j] for i in a for j in b if i!=j]); G={g:[i for i in range(m) if sg[i]==g] for g in dict.fromkeys(sg)}
for a in G: print(f"{a:12s}"," ".join(f"{off(G[a],G[b]):+.2f}" for b in G))
