import json
from PIL import Image,ImageDraw,ImageFont
k=json.load(open('artist/key/key.json'))['shadows'];c={s:x for x,s in k.items()};F=lambda z,b='':ImageFont.truetype(f'C:/Windows/Fonts/segoeui{b}.ttf',z)
G=[('Scribe 2',['D2','E1','E2','F3','G2'],'#2a78d6'),('Scribe 5',['F1'],'#eb6834'),('Scribe 1',['D1','D3','D4','E3','E4','F2','F4','G1','G3','G4'],'#8a8984')]
fo=dict(zip('DEFG',(25,33,41,49)));W=1200;h=290;H=150+sum(80+len(s)*(h+14) for _,s,_ in G)+20;I=Image.new('RGB',(W,H),'#fcfcfb');d=ImageDraw.Draw(I)
d.text((40,28),'Plant shadows, sorted by who wrote the words',font=F(42,'b'),fill='#1d1d1b');d.text((40,90),'Each row is one folded sheet with four plants. Blind readers did not know the scribes.',font=F(25),fill='#55534e');y=150
for n,S,col in G:
    d.text((40,y+18),f'{n}: {len(S)} sheet'+('s' if len(S)>1 else ''),font=F(34,'b'),fill='#1d1d1b');y+=80
    for s in S:
        d.rectangle((40,y,50,y+h),fill=col);i=Image.open(f'artist/decks/shadows/{c[s]}.png').convert('RGB');i=i.resize((1010,round(i.height*1010/i.width)));I.paste(i,(150,y+4))
        a=fo[s[0]]+int(s[1])-1;b=fo[s[0]]+8-int(s[1]);d.text((62,y+100),f'{a}\n+ {b}',font=F(26),fill='#55534e');y+=h+14
I.save('artist/shadows_by_scribe.png',optimize=True);print(I.size)
