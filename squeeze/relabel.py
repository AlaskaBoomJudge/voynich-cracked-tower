"""Label changes asked for by the attacker, painted onto the finished picture (the photo strips behind pic.py were not kept)."""
from PIL import Image,ImageDraw,ImageFont
F=lambda n:ImageFont.truetype("C:/Windows/Fonts/arial.ttf",n); im=Image.open("squeeze/squeeze.png").convert("RGB"); d=ImageDraw.Draw(im); bg=im.getpixel((5,5)); g=(80,80,80)
for box,at,s,n,c in(((30,80,1390,125),(40,84),"Eight line ends, picked by hand. Arrow = place measured.",28,g),((30,1355,575,1405),(40,1361),"Mid-line words, inner y or n (170)",28,(25,25,25)),((30,1600,1390,1660),(40,1590),"Readers saw no space there, so small gaps are expected.",28,g)):
    d.rectangle(box,fill=bg); d.text(at,s,font=F(n),fill=c)
d.text((40,1634),"Photos: Beinecke Library, Yale University, MS 408, public domain. Contrast raised.",font=F(26),fill=g); im.save("squeeze/squeeze.png")
