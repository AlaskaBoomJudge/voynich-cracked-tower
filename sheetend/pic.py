import sys; sys.path.insert(0,"sheetend"); from run import *; from PIL import Image,ImageDraw,ImageFont
F=lambda s,b=0:ImageFont.truetype("C:/Windows/Fonts/"+("segoeuib.ttf" if b else "segoeui.ttf"),s); K=2
I=Image.new("RGB",(1500*K,1240*K),"#fcfcfb"); d=ImageDraw.Draw(I); T="#0b0b0b"; S="#52514e"; C=("#2a78d6","#eb6834")
t=lambda x,y,s,z,b=0,f=T: d.text((x*K,y*K),s,font=F(z*K,b),fill=f)
def dot(x,y,c,hollow=0,r=11): d.ellipse([(x-r)*K,(y-r)*K,(x+r)*K,(y+r)*K],fill="#fcfcfb" if hollow else c,outline="#8a8984" if hollow else "#fcfcfb",width=(3 if hollow else 2)*K)
t(50,30,"Does a whole sheet choose its ending, or just the page?",42,1); t(50,90,"Each row is one folded sheet, each dot is one page. Further right = more words end in -aiin instead of -ain.",25,0,S)
dot(62,155,C[0]); t(82,137,"first half of the sheet",24); dot(372,155,C[1]); t(392,137,"other half of the same sheet",24); dot(752,155,0,1); t(772,137,"page f76r (left out of the main test)",24)
X=lambda v:330+v*1080; G=groups(); y=215
def rate(L): x=[a for l in L for w in l for a,_ in ain(w)]; return np.mean(x)
f76=rate([l for l,_,_ in PG["f76r"]])
for g,h in(("stars, scribe 3","Star section"),("bathing, scribe 2","Bathing section")):
    t(50,y,h,29,1); y+=62; s=G[g]; y0=y-24
    m={k:np.mean([a for _,L in ps for l in L for w in l for a,_ in ain(w)]) for k,ps in s.items()}
    y1=y0+len(s)*62-14
    for v in(0,.25,.5,.75,1): d.line([X(v)*K,y0*K,X(v)*K,y1*K],fill="#e6e5e0",width=K); w=d.textlength(f"{v:.0%}",font=F(21*K))/K; t(X(v)-w/2,y1+2,f"{v:.0%}",21,0,S)
    for k in sorted(s,key=lambda k:-m[k]):
        lf=sorted({key(n)[0] for n,_ in s[k]}); vals=[(rate(L),lf.index(key(n)[0])) for n,L in s[k]]; t(50,y-17,f"sheet {lf[0]}|{lf[1]}",25)
        a=[v for v,_ in vals]+([f76] if lf[0]==76 else []); d.line([X(min(a))*K,y*K,X(max(a))*K,y*K],fill="#c3c2b7",width=3*K)
        if lf[0]==76: dot(X(f76),y,0,1)
        for v,i in vals: dot(X(v),y,C[i])
        y+=62
    y+=62
t(50,y-20,"Probably both. Pages on one sheet tend to sit near each other, but they also spread out.",27,1); t(50,y+22,"The page part is certain. The sheet part is close to the line: chance about 1 in 20.",25,0,S)
I=I.crop((0,0,1500*K,int(y+75)*K)).resize((1500,int(y+75)),Image.LANCZOS); I.save("sheetend/sheetend.png"); print(I.size)
