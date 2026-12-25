"""Draw boxes (blue), box centres (blue tick) and ink heights (red) for looking by eye."""
import sys,json,gzip
from PIL import Image,ImageDraw
from measure import H,W
D=json.load(gzip.open(H+'/words.json.gz'))
for p in sys.argv[2:]:
    im=Image.open(f'{W}/data/raw/beinecke_half/{p}.jpg').convert('RGB'); d=ImageDraw.Draw(im)
    ys=[];
    for x0,x1,yc,hh,y,*_ in D[p]:
        d.rectangle((x0,yc-hh/2,x1,yc+hh/2),outline=(60,90,255)); ys.append(yc)
        if y: d.line((x0,y,x1,y),fill=(255,0,0),width=2)
    im.crop((0,max(0,int(min(ys)-60)),im.width,min(im.height,int(max(ys)+60)))).save(f'{sys.argv[1]}/ov_{p}.jpg')
