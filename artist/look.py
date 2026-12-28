"""Page scans in the shuffled order, 3 to a picture, with a grid in page pixels. python look.py KEYDIR"""
import sys,common as M
from PIL import Image,ImageDraw,ImageFont
K=sys.argv[1];o=M.order(K);F=ImageFont.truetype('arial.ttf',16);Z=.5
for b in range(0,64,3):
    im=[]
    for i in range(b,min(b+3,64)):
        a=Image.open(f'{M.R}/data/raw/beinecke_half/{o[i]}.jpg').convert('RGB');w,h=a.size;a=a.resize((int(w*Z),int(h*Z)),Image.LANCZOS)
        d=ImageDraw.Draw(a,'RGBA')
        for x in range(0,w,100):
            d.line((x*Z,0,x*Z,h*Z),fill=(0,0,255,130 if x%500==0 else 45))
            if x%200==0:d.text((x*Z+1,0),str(x),fill=(0,0,200),font=F)
        for y in range(0,h,100):
            d.line((0,y*Z,w*Z,y*Z),fill=(0,0,255,130 if y%500==0 else 45))
            if y%200==0:d.text((0,y*Z),str(y),fill=(0,0,200),font=F)
        d.text((a.width-60,20),f'#{i}',fill=(255,0,0),font=ImageFont.truetype('arial.ttf',30));im.append(a)
    W=Image.new('RGB',(sum(a.width for a in im)+20,max(a.height for a in im)),'white');x=0
    for a in im:W.paste(a,(x,0));x+=a.width+10
    W.save(f'{K}/views/look{b//3:02d}.png')
print(W.size)
