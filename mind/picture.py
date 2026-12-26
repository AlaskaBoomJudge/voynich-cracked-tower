import json,numpy as np; from PIL import Image,ImageDraw,ImageFont
F=lambda n,b=0:ImageFont.truetype("C:/Windows/Fonts/"+("segoeuib.ttf" if b else "segoeui.ttf"),n)
W=1400; ink,mut,bg,blue,org,gr=(20,20,20),(82,82,80),(252,252,251),(42,120,214),(235,104,52),(150,150,146); im=Image.new("RGB",(W,2700),bg); d=ImageDraw.Draw(im); R=[json.load(open(f"mind/zl_f{k}_s1.json")) for k in range(8)]
T=lambda x,y,s,n=28,b=0,c=ink,a="la":d.text((x,y),s,font=F(n,b),fill=c,anchor=a)
T(40,24,"How Jackdaw thinks",54,1); T(40,102,"A tiny AI that guesses the next Voynich letter, opened up",32,0,mut)
y=175; T(40,y,"1. Reading one real line (page 103r)",38,1); T(40,y+52,"Bar = chance it gave the letter that really came. Below: its first guess.",28,0,mut)
up={"C":"ch","S":"sh","T":"cth","K":"ckh","P":"cph","F":"cfh"," ":"_","\n":"end"}; ex=json.load(open("mind/example.json"))[:19]; w=(W-80)/len(ex); y0=y+300
for i,(c,p,o) in enumerate(ex):
    x=40+i*w; g=o[0][0]; h=max(3,p*180); d.rounded_rectangle((x+6,y0-h,x+w-6,y0),4,fill=blue if g==c else org); T(x+w/2,y0+26,up.get(c,c),34,1,a="mm"); T(x+w/2,y0+70,up.get(g,g),28,0,blue if g==c else org,"mm"); T(x+w/2,y0-h-18,f"{100*p:.0f}",26,0,mut,"mm")
T(40,y0+100,"Blue: first guess right.  Orange: wrong.  _ is a space.",28,0,mut)
y=y0+175; T(40,y,"2. How much does looking back help?",38,1); T(40,y+52,"Surprise left per letter when a copy is trained with only this view. Shorter = better.",28,0,mut); y+=105
s={k:np.mean([r["scope"][k][0] for r in R]) for k in("itself","word","line")}; s=dict(itself=2.29,word=2.06,line=1.93,all=1.85)   # fair views, mind/attack, sheet groups 0 and 3
for k,l in(("itself","Only the last letter"),("word","+ the word so far"),("line","+ the line so far"),("all","+ earlier lines")):
    T(40,y+22,l,30,a="lm"); d.rounded_rectangle((420,y+4,420+s[k]*300,y+40),4,fill=blue); T(432+s[k]*300,y+22,f"{s[k]:.2f}",30,1,a="lm"); y+=52
y+=35; T(40,y,"3. Its 12 “eyes”: where each one looks",38,1); T(40,y+52,"I built in how far each eye reaches. Number = harm when it is shut.",28,0,mut); y+=105
L=np.mean([r["look"] for r in R],0); G=[("This word",(0,1,2,3),(16,72,140)),("Word before",(4,),(74,145,226)),("Rest of line",(5,),(166,204,243)),("Earlier lines",(6,),(205,205,200))]; x=250
for n,_,c in G: d.rounded_rectangle((x,y+4,x+28,y+32),4,fill=c); T(x+38,y+18,n,28,a="lm"); x+=80+d.textlength(n,font=F(28))
y+=48
for h in range(4):
    T(40,y+48,["Near eyes","Line eyes","Page eyes","Page eyes"][h],30,1,a="lm")
    for l in range(3):
        x=250+l*370; k=np.mean([r["kill"][f"h{l}.{h}"][0] for r in R])*1000; a=x
        for n,q,c in G: b=a+L[l][h][list(q)].sum()*340; d.rectangle((a,y+38,max(a,b-2),y+74),fill=c); a=b
        T(x,y+18,f"layer {l+1}:  {k:.0f}",28,0,ink,"lm")
    y+=92
y+=30; T(40,y,"4. What it keeps track of",38,1); T(40,y+52,"How often its inner numbers give the right answer on other pages (paragraph ends are marked).",28,0,mut); y+=105
P=lambda RR,k:np.mean([max(r["probe"][k]["layers"]) for r in RR if k in r["probe"]])
C=[json.load(open(f"mind/{t}_{a}f{k}_s8.json")) for t,a in(("zl",""),("latin","latin_")) for k in(0,3)]; Z,A=C[:2],C[2:]
for l,k,ch in(("First line of a paragraph?","first line of a paragraph",.78),("Which word of the line?","word number in line",.26)):
    T(40,y+36,l,30,a="lm")
    for q,(n,RR,c) in enumerate((("Voynich",Z,org),("Latin",A,gr))):
        v=P(R if n=="Voynich" else RR,k); d.rounded_rectangle((480,y+q*36,480+v*560,y+30+q*36),4,fill=c); T(494+(max(v,ch) if v<ch and ch-v<.2 else v)*560,y+15+q*36,f"{100*v:.0f}% {n}",28,0,a="lm")
    d.line((480+ch*560,y-6,480+ch*560,y+72),fill=ink,width=3); y+=100
T(40,y,"Black line = an untrained AI. The Latin ignores its lines, so training dropped them.",28,0,mut); y+=55
im.crop((0,0,W,y+10)).save("mind/mind.png"); print(y,P(Z,"word number in line"),P(A,"word number in line"))
