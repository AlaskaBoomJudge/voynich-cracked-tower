"""Contact sheets: rows = sheets, left leaf | right leaf. args: outdir"""
import json,sys,os
from PIL import Image,ImageDraw
H=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));K=json.load(open(H+'/key/key.json'))
for d in('gray','color'):
    for n,v in K[d].items():
        sh=sorted({x['sheet'] for x in v['codes'].values()});W=Image.new('RGB',(1500,len(sh)*430),'white');D=ImageDraw.Draw(W)
        for c,x in v['codes'].items():
            im=Image.open(f'{H}/decks/{d}/{n}/{c}.png').convert('RGB');im.thumbnail((740,410));h='XY'.index(c[0]);i=sh.index(x['sheet'])
            W.paste(im,(h*750,i*430+15));D.text((h*750+3,i*430+2),f"{x['sheet']} f{x['leaf']} {im.size}",fill='red')
        W.save(f"{sys.argv[1]}/{d}_{v['booklet']}.png")
