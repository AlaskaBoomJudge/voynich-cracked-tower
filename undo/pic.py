import sys; sys.path[:0]=["path","pixels"]
exec(open("undo/edges.py",encoding="utf8").read().split('print("1 WHICH')[0])
from PIL import Image,ImageDraw,ImageFont
S=2; WW,HH=1900,1330; im=Image.new("RGB",(WW*S,HH*S),(17,17,20)); d=ImageDraw.Draw(im); F=lambda n,b=0:ImageFont.truetype("C:/Windows/Fonts/"+("seguisb.ttf" if b else "segoeui.ttf"),int(n*S)); tx=lambda x,y,s,n,c=(200,200,208),b=0,a="la":(d.text((x*S,y*S),s,font=F(n,b),fill=c,anchor=a),d.textlength(s,font=F(n,b))/S)[1]
X=lambda s:s.replace("C","ch").replace("S","sh").replace("T","cth").replace("K","ckh"); I=Counter(w for *_,p,w in R if p=="I"); E={z:Counter(w for *_,p,w in R if p==z) for z in ("F","T1","E")}; f=lambda z,w:1000*E[z][w]/sum(E[z].values()); g=lambda w:1000*I[w]/sum(I.values()); hot,cold,wh=(255,95,150),(110,190,255),(240,240,245)
tx(50,24,"Edge words look like ordinary words with a changed edge",50,"white",1); tx(50,92,"Bars: uses per 1,000 words, at the edge (pink) and in the middle of lines (blue).",27)
cols=[("Line start: a sign added in front","F",["yCeey","ySey","dSedy","dCedy","saiin","sol","tCedy"],lambda w:w[1:]),("Paragraph start: a tall letter added","T1",["pol","polaiin","pCor","pCedar","pCeol","tCedy","tSedy"],lambda w:w[1:]),("Line end: m where r is usual","E",["am","dam","otam","okam","qokam","om","Cam"],lambda w:w[:-1]+"r")]
mx=45
for c,(t,z,ws,h) in enumerate(cols):
    x=50+c*620; tx(x,158,t,30,"white",1)
    for i,w in enumerate(ws):
        y=222+i*142; p=h(w); d.rounded_rectangle((x*S,y*S,(x+580)*S,(y+126)*S),12*S,fill=(28,28,34))
        if z!="E": a=tx(x+16,y+4,X(w[0]),36,hot,1); tx(x+16+a,y+4,X(w[1:]),36,wh,1); tx(x+16,y+66,X(p),36,wh,1)
        else: a=tx(x+16,y+4,X(w[:-1]),36,wh,1); tx(x+16+a,y+4,"m",36,hot,1); b=tx(x+16,y+66,X(w[:-1]),36,wh,1); tx(x+16+b,y+66,"r",36,cold,1)
        for yy,q in ((y+8,w),(y+70,p)):
            for k,(v,cl) in enumerate(((f(z,q),hot),(g(q),cold))): L=max(2,min(300,v*300/mx)); d.rounded_rectangle(((x+205)*S,(yy+k*21)*S,(x+205+L)*S,(yy+k*21+15)*S),4*S,fill=cl); tx(x+213+L,yy+k*21-4,f"{v:.1f}",17)
tx(50,1230,"Top word: common at that edge, rare inside lines. Bottom word: the same word without the change. Examples were picked to show the pattern.",22,(160,160,170)); tx(50,1264,"EVA letters are labels for shapes, not sounds. Scribes 1 to 3, lines of five or more words. Line-edge oddities have been described since the 1970s (Currier).",22,(160,160,170))
im.resize((WW,HH),Image.LANCZOS).save("undo/edges.png"); print(max(g(w) for w in I),[(w,round(f(z,w),1),round(g(w),1),h(w),round(g(h(w)),1)) for t,z,ws,h in cols for w in ws])
