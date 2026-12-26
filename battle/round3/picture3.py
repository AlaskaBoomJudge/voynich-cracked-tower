"""battle/round3/round3.png from board.json and pagecopy.json"""
import json; from pathlib import Path; from PIL import Image,ImageDraw,ImageFont
H=Path(__file__).resolve().parent; D=json.load(open(H/"board.json")); C={k:sum(v.values())/4 for k,v in json.load(open(H/"pagecopy.json")).items()}
Fo=lambda n,b=0:ImageFont.truetype("C:/Windows/Fonts/"+("segoeuib.ttf" if b else "segoeui.ttf"),n)
W=1400; ink=(11,11,11); mut=(82,81,78); bg=(252,252,251); BL=(42,120,214); OR=(235,104,52); GR=(138,137,132); LT=(240,239,235); im=Image.new("RGB",(W,3000),bg); d=ImageDraw.Draw(im)
N=dict(kestrel="Kestrel (Astra)",skribe="Skribe (Quadrada)",pen="Pen-and-paper rules (ours)",drift="Drift wheel (ours)",echo="Echo wheel (ours)",jackdaw="Jackdaw (ours)",line="Line maker (adourish)",big="Big wheel (ours)",stream="Sign stream (ours)",e3="E3 (Beyer)",markelov="Copier (Markelov)",markelov_rep="Copier, our repairs",chain="Letter chain",syll="Syllables (SachekDenis)",shuffled="Shuffled real words",grille="Chained grille (lingengyuan)")
def t(x,y,s,n=28,b=0,f=ink,a="la"):
    d.text((x,y),s,font=Fo(n,b),fill=f,anchor=a); q=d.textbbox((x,y),s,font=Fo(n,b),anchor=a); assert q[0]>=0 and q[2]<=W-16,(s,q)
y=30; t(40,y,"Battle of the fakes, round three",52,1); y+=76
for s in ("Kestrel still leads everywhere, but it borrows most of each page's words","from one real page. The two newcomers, in orange, struggle."): t(40,y,s,32); y+=42
y+=24; X=[500,800,1100]; CW=270; rh=54
for x,h,s in zip(X,("Our checklist","Detective","Page copying"),(("100 = like","the book"),("picks the real page,","50% = fooled"),("words one real","page can supply"))):
    t(x,y,h,30,1); [t(x,y+38+32*k,q,26,0,mut) for k,q in enumerate(s)]
y+=116
def bar(x,y,v,mx,txt,c):
    d.text((x+74,y+rh/2),txt,font=Fo(28,1),fill=ink,anchor="rm"); a=x+86; w=CW-100; d.rounded_rectangle((a,y+14,a+w,y+rh-14),5,fill=LT); d.rounded_rectangle((a,y+14,a+max(8,w*v/mx),y+rh-14),5,fill=c)
def row(i,name,y,c,b=0): 
    d.text((40,y+rh/2),name,font=Fo(28,b),fill=ink,anchor="lm"); assert d.textlength(name,font=Fo(28,b))<450,name
    bar(X[0],y,D["j1"][i],100,f"{D['j1'][i]:.0f}",c); bar(X[1],y,D["det"][i],100,f"{D['det'][i]:.0f}%",c); q=C["JUDGED" if i=="REAL" else i]; bar(X[2],y,q,100,f"{q:.0f}%",c)
row("REAL","Real Voynich pages",y,GR,1); y+=rh+8; d.line((40,y,W-40,y),fill=(200,200,198),width=2); y+=8
for i in D["o1"]: row(i,N[i],y,OR if i in("line","grille") else BL,int(i in("kestrel","line","grille"))); y+=rh
y+=18; NOTE=json.load(open(H/"notes.json",encoding="utf8")) if (H/"notes.json").exists() else ["Draft."]
for s in NOTE: t(40,y,s,27,0,mut); y+=37
im.crop((0,0,W,y+24)).save(H/"round3.png"); print(y)
