"""The page-against-page map with labels (user's request, 2026-12-24)."""
import sys; sys.path.insert(0,"pixels")
s=open("pixels/gallery.py",encoding="utf8").read().split("\n"); i7=next(i for i,l in enumerate(s) if l.startswith("# 7 families")); g="\n".join(l for l in s[:i7] if not l.startswith("tiles(") and ".save(" not in l); exec(g)
import re
raw=open("data/raw/zl/ZL3b-n.txt",encoding="utf8",errors="replace").read(); meta={m[1]:dict(re.findall(r"\$(\w)=(\w)",m[2])) for m in re.finditer(r"(?m)^<(f[^.>,\s]+)>\s*<!([^>]*)>",raw)}
Q=[(n,[w for l in L for w in l]) for n,L in ALL]; Q=[q for q in Q if len(q[1])>=30]; X=np.array([np.mean([f6[w] for w in q],0) for _,q in Q]); X=X-X.mean(0); X/=np.linalg.norm(X,axis=1,keepdims=True); M=X@X.T; m=len(M); N=[n for n,_ in Q]; at=lambda f:N.index(f)
S=[("PLANTS",0),("STARS & ZODIAC",at("f67r1")),("BATHING",at("f75r")),("PLANTS & JARS",at("f87r")),("STAR LIST",at("f103r"))]; E=[b for _,b in S[1:]]+[m]
L=[(meta.get(n) or {}).get("L") for n in N]; H=[(meta.get(n) or {}).get("H") for n in N]
off=lambda A,B:np.mean([M[i,j] for i in A for j in B if i!=j]); rg=[range(b,e) for (_,b),e in zip(S,E)]
print("pages",m); print("mean likeness between sections\n",np.array([[round(off(a,b),2) for b in rg] for a in rg]))
pA,pB=[i for i in rg[0] if L[i]=="A"],[i for i in rg[0] if L[i]=="B"]; print("plants A-A",round(off(pA,pA),2),"B-B",round(off(pB,pB),2),"A-B",round(off(pA,pB),2),len(pA),len(pB)); print("plants B with bathing/star list",round(off(pB,rg[2]),2),round(off(pB,rg[4]),2),"plants A with",round(off(pA,rg[2]),2),round(off(pA,rg[4]),2))
if len(sys.argv)<2: sys.exit()
Ft=lambda n,b=0:ImageFont.truetype("C:/Windows/Fonts/"+("seguisb.ttf" if b else "segoeui.ttf"),n); k=7; x0,y0=330,330; P=m*k
im=Image.new("RGB",(x0+P+1010,y0+P+150),(17,17,20)); d=ImageDraw.Draw(im); d.text((60,34),"Every page of the Voynich Manuscript against every other page",font=Ft(58,1),fill="white"); d.text((60,112),"Each tiny square compares two pages. Bright: the words on them are built alike. Dark: built differently.",font=Ft(33),fill=(200,200,208))
im.paste(Image.fromarray(np.array([[ramp((v+.45)/1.2,FIRE) for v in r] for r in M],np.uint8)).resize((P,P),0),(x0,y0))
CA,CB,CN=(238,107,166),(80,200,100),(95,95,102); HC={"1":(120,170,250),"2":(250,190,70),"3":(170,120,240),"4":(90,215,210),"5":(240,120,90)}
for i in range(m):
    a,b=x0+i*k,y0+i*k; c=CA if L[i]=="A" else CB if L[i]=="B" else CN; h=HC.get(H[i],CN)
    d.rectangle((a,y0-26,a+k-1,y0-6),fill=c); d.rectangle((x0-26,b,x0-6,b+k-1),fill=c); d.rectangle((a,y0-50,a+k-1,y0-30),fill=h); d.rectangle((x0-50,b,x0-30,b+k-1),fill=h)
for (t,b),e in zip(S,E):
    a,z=x0+b*k,x0+e*k; f=Ft(27,1)
    if b: 
        for u in range(0,P,16): d.line((a,y0+u,a,y0+u+7),fill=(255,255,255)); d.line((x0+u,y0+b*k,x0+u+7,y0+b*k),fill=(255,255,255))
    for j,w in enumerate(t.split(" & ") if " & " in t else [t]): w=w+(" &" if j==0 and " & " in t else ""); n=(2 if " & " in t else 1); d.text(((a+z)/2,y0-60-(n-1-j)*32),w,font=f,fill="white",anchor="mb"); d.text((x0-62,y0+(b+e)/2*k+(j-(n-1)/2)*32),w,font=f,fill="white",anchor="rm")
def mark(n,x,y): d.ellipse((x-25,y-25,x+25,y+25),fill="white",outline=(17,17,20),width=4); d.text((x,y-1),str(n),font=Ft(33,1),fill=(17,17,20),anchor="mm")
c=lambda r:(r[0]+r[-1]+1)/2*k; pos=[(c(rg[2])-12,c(rg[2])-20),(c(rg[4]),c(rg[4])),(c(rg[4]),c(rg[2])-20),(at("f45r")*k,at("f33r")*k),(c(rg[4]),at("f15r")*k)]
for i,(a,b) in enumerate(pos): mark(i+1,x0+a,y0+b)
tx=x0+P+60; y=y0; notes=[("Bathing pages","A tight bright block: these pages are built very much alike."),("Star list pages","Another tight block, at the end of the book."),("Bathing against star list","Different pictures, yet still fairly alike. Both are in style B."),("The plaid in the plant pages","Style A and style B pages are mixed together here. A matches A, B matches B, so you get stripes."),("Plants against star list","Mostly dark: the early plant pages are in style A and the star list is in B.")]
def wrap(t,f,w):
    o=[""]
    for q in t.split():
        if d.textlength(o[-1]+" "+q,font=f)>w: o.append(q)
        else: o[-1]=(o[-1]+" "+q).strip()
    return o
for i,(h,t) in enumerate(notes):
    mark(i+1,tx+25,y+24); d.text((tx+68,y),h,font=Ft(36,1),fill="white"); y+=52
    for l in wrap(t,Ft(31),850): d.text((tx+68,y),l,font=Ft(31),fill=(200,200,208)); y+=41
    y+=26
y+=6; d.text((tx,y),"The bright diagonal is each page against itself.",font=Ft(31),fill=(200,200,208)); y+=76
d.text((tx,y),"Strips along the edges",font=Ft(34,1),fill="white"); y+=56
def key(items,y):
    x=tx
    for q,t in items: d.rectangle((x,y+8,x+28,y+36),fill=q); d.text((x+40,y),t,font=Ft(30),fill=(215,215,222)); x+=72+d.textlength(t,font=Ft(30))
d.text((tx,y),"Inner: writing style",font=Ft(30),fill=(200,200,208)); y+=44; key([(CA,"A"),(CB,"B"),(CN,"not marked")],y); y+=64; d.text((tx,y),"Outer: scribe",font=Ft(30),fill=(200,200,208)); y+=44; key([(HC[q],q) for q in "12345"]+[(CN,"not marked")],y); y+=84
d.text((tx,y),"Brightness",font=Ft(34,1),fill="white"); y+=54
for u in range(620): d.line((tx+u,y,tx+u,y+34),fill=tuple(int(q) for q in ramp(u/620,FIRE)))
d.text((tx,y+42),"unlike",font=Ft(29),fill=(200,200,208)); d.text((tx+620,y+42),"alike",font=Ft(29),fill=(200,200,208),anchor="ra")
d.text((60,y0+P+40),f"{m} pages with 30 or more words, in book order. Compares spelling habits, not meaning, so it is not evidence that the text says something. Style and scribe marks come from the ZL transcription.",font=Ft(28),fill=(160,160,170)); d.text((60,y0+P+82),"github.com/AlaskaBoomJudge/voynich-cracked-tower",font=Ft(28),fill=(160,160,170))
im.save("pixels/page_map_labelled.png"); print(im.size)
