from map import *
# 1: whole book
W=2160; cw,ch=9,9; x0=40; x,y=x0,340; rowh=0; pos=[]
KIND={"H":"plants","A":"sky","C":"rosettes","B":"bathing","P":"jars","S":"star list","T":"text only","Z":"zodiac"}
def key(n): return ["B","S","H"].count(meta[n]["I"])
for n in PG:
    cols=max(max(q for _,q,_,_ in R[n])+1,7); rows=max(i for i,*_ in R[n])+1; w=cols*cw; h=rows*ch+30
    if x+w>W-40: x=x0; y+=rowh+16; rowh=0
    pos.append((n,x,y)); x+=w+16; rowh=max(rowh,h)
H=y+rowh+40; im=Image.new("RGB",(W,H),bg); d=ImageDraw.Draw(im)
d.text((40,30),"The surprise map: the running text",font=F(68,1),fill=ink)
d.text((40,118),"Each box is one word, each block one page, in book order. Darker red = Jackdaw did not see it coming.",font=F(36),fill=mut)
d.text((40,164),"Every page was rated by a copy of Jackdaw that never studied that sheet.",font=F(36),fill=mut); d.text((40,210),"Red = rare spelling for a word of its length, not a mistake or a message. Labels and ring text are left out.",font=F(36),fill=mut); legend(d,230,276,500)
for n,x,y in pos:
    d.text((x,y),n,font=F(20),fill=mut)
    for i,q,w,b in R[n]: a,c=x+q*cw,y+28+i*ch; d.rectangle((a,c,a+cw-2,c+ch-2),fill=col(sc(b)))
im.save("tinyai/surprise_map.png"); print(im.size)
# 2: close-ups with the words
def page(n,name,title,sub,top=99,fs=30):
    f=F(fs); L=defaultdict(list)
    for i,q,w,b in R[n]:
        if i<top: L[i].append((w.translate(UN),sc(b)))
    wd=lambda t:f.getlength(t)+16; W=int(max(1400,max(sum(wd(t)+6 for t,_ in v) for v in L.values())+80)); H=190+len(L)*(fs+20)+90
    im=Image.new("RGB",(W,H),bg); d=ImageDraw.Draw(im); d.text((40,24),title,font=F(48,1),fill=ink); d.text((40,92),sub,font=F(30),fill=mut); y=160
    for i in sorted(L):
        x=40
        for t,v in L[i]: c=col(v); d.rounded_rectangle((x,y,x+wd(t),y+fs+13),6,fill=c); d.text((x+8,y+fs/2+6),t,font=f,fill="white" if sum(c)<400 else ink,anchor="lm"); x+=wd(t)+6
        y+=fs+20
    legend(d,230,y+24,420); im.save(name); print(name,im.size)
page("f77v","tinyai/close_f77v.png","One of the two most predictable pages","Page f77v, bathing section. The biggest shock is rohr, on line 2.")
page("f105v","tinyai/close_f105v.png","Page f105v, from the star list","Color = how rare the spelling is among words of the same length.")
