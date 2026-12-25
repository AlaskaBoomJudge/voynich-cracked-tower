"""tinyai/context.png: gain from longer memory, Voynich v Latin (two hidden groups each)"""
import re
from collections import defaultdict
from PIL import Image,ImageDraw,ImageFont
D=defaultdict(list)
for l in open("tinyai/gpu/ctx.txt"):
    m=re.search(r"^(\w+) ctx (\d+).*val ([\d.]+)",l)
    if m: D[m[1],int(m[2])].append(float(m[3]))
C=[12,24,48,96,192,384,768,1536]; A={k:sum(v)/len(v) for k,v in D.items()}
for t in("zl","latin"):
    print(t,[round(A[t,c],3) for c in C],"n",{len(D[t,c]) for c in C}); g=lambda a,b,v:100*(1-v[b]/v[a])
    for a,b in((12,384),(48,384),(384,1536)):
        print("  ",a,b,"mean %.1f%%"%g(a,b,{c:A[t,c] for c in C}),"groups",["%.1f"%(100*(1-D[t,b][i]/D[t,a][i])) for i in(0,1)])
F=lambda n,b=0:ImageFont.truetype("C:/Windows/Fonts/"+("segoeuib.ttf" if b else "segoeui.ttf"),n)
W,H=1400,1010; ink=(20,20,20); mut=(82,82,80); im=Image.new("RGB",(W,H),(252,252,251)); d=ImageDraw.Draw(im)
d.text((40,28),"How far back does it pay to remember?",font=F(50,1),fill=ink)
d.text((40,98),"Guessing saved, compared with remembering only 12 letters",font=F(30),fill=mut)
S={t:[100*(1-A[t,c]/A[t,12]) for c in C] for t in("zl","latin")}; top=5*(int(max(map(max,S.values()))/5)+1)
X=lambda i:130+i*128; Y=lambda v:830-v/top*640
for v in range(0,top+1,5): d.line((110,Y(v),1050,Y(v)),fill=(225,225,222),width=2); d.text((98,Y(v)),f"{v}%",font=F(28),fill=mut,anchor="rm")
for i,c in enumerate(C): d.text((X(i),850),f"{c:,}",font=F(28),fill=ink,anchor="ma")
d.text((590,896),"letters of memory",font=F(28),fill=mut,anchor="ma")
for t,col,n in(("zl",(42,120,214),"Jackdaw (Voynich)"),("latin",(235,104,52),"Monedula (Latin)")):
    p=[(X(i),Y(v)) for i,v in enumerate(S[t])]; d.line(p,fill=col,width=5,joint="curve")
    for x,y in p: d.ellipse((x-9,y-9,x+9,y+9),fill=col,outline=(252,252,251),width=2)
    d.text((1062,p[-1][1]),n,font=F(32,1),fill=ink,anchor="lm")
d.text((40,952),"Average of two hidden groups of pages, one training run each. One Latin book only.",font=F(27),fill=mut)
im.save("tinyai/context.png")
