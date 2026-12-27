"""Pairs side by side: lines above, shadows below. python contact.py OUT f1 f2 [f1 f2 ...]"""
import sys,json
from PIL import Image,ImageDraw
K=json.load(open('key/key.json'));loc={d:{v['leaf']:f'decks/{d}/{n}/{c}.png' for n,g in K[d].items() for c,v in g['codes'].items()} for d in('lines','shadows')}
L=list(map(int,sys.argv[2:]));H=420;R=[]
for i in range(0,len(L),2):
    for d in('lines','shadows'):
        a=[Image.open(loc[d][l]).convert('L') for l in L[i:i+2]];a=[x.resize((x.width*H//x.height,H),Image.LANCZOS) for x in a];w=Image.new('L',(a[0].width+a[1].width+30,H+6),128)
        w.paste(a[0],(0,0));w.paste(a[1],(a[0].width+30,0));ImageDraw.Draw(w).text((5,5),f'f{L[i]} | f{L[i+1]}',fill=0);R.append(w)
W=Image.new('L',(max(r.width for r in R),sum(r.height for r in R)),255);y=0
for r in R:W.paste(r,(0,y));y+=r.height
W.save(sys.argv[1])
