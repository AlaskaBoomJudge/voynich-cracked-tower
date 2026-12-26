"""tinyai/context.png: what a longer memory saves (48 -> 384 letters), four hidden groups each"""
import re; from collections import defaultdict; from PIL import Image,ImageDraw,ImageFont
V={}
for l in open("tinyai/gpu/re.txt"):
    m=re.match(r"(\w+) (\d+) (\d) DONE.*val ([\d.]+).*test ([\d.]+)",l)
    if m: V[m[1],int(m[2]),int(m[3])]=(float(m[4]),float(m[5]))
G={t:[[100*(1-V[t,384,k][i]/V[t,48,k][i]) for k in(0,3,1,5)] for i in(0,1)] for t in("zl","zl_lines","zl_mix","latin","latin_mix")}
for t,g in G.items(): print(t,"val %.1f%%"%(sum(g[0])/4),[round(x,1) for x in g[0]],"test %.1f%%"%(sum(g[1])/4),[round(x,1) for x in g[1]])
F=lambda n,b=0:ImageFont.truetype("C:/Windows/Fonts/"+("segoeuib.ttf" if b else "segoeui.ttf"),n); im=Image.new("RGB",(1400,760),(252,252,251)); d=ImageDraw.Draw(im); ink=(11,11,11); mut=(82,81,78)
d.text((40,28),"Does it pay to remember the page?",font=F(46,1),fill=ink); d.text((40,92),"Guessing saved when the small AI remembers 384 letters and not just 48",font=F(27),fill=mut)
R=[("zl","Voynich"),("zl_lines","Voynich, lines shuffled"),("zl_mix","Voynich, words shuffled"),("latin","Latin book"),("latin_mix","Latin, words shuffled")]
for i,(t,n) in enumerate(R):
    y=175+i*98; v=sum(G[t][0])/4; c=(42,120,214) if t[0]=="z" else (235,104,52); d.text((40,y+6),n,font=F(29),fill=ink); d.rounded_rectangle((430,y,430+max(v,.05)*160,y+46),4,fill=c)
    for x in G[t][0]: d.ellipse((430+x*160-6,y+17,430+x*160+6,y+29),fill=(255,255,255),outline=ink,width=2)
    d.text((430+max([v]+G[t][0])*160+20,y+4),f"{v:.1f}%",font=F(29,1),fill=ink)
d.text((40,690),"Bar: average of four hidden groups of pages (dots). One Latin book, one training run each.",font=F(24),fill=mut); im.save("tinyai/context.png")
