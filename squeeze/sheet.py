"""Contact sheets. mode 'where': tick at the measured gap with the signs named (checks placing). mode 'blind': no label, no tick text."""
from groups import *
from PIL import ImageDraw,ImageFont
def crop(r,o,d,half=62,s=3):
    x=int(o["gs"][d["j"]]+d["g"]*U/2); G=np.pad(r["G"],((0,0),(half,half))); g=G[:,x:x+2*half][UP-42:UP+34]; g=np.clip(g/max(o["hi"],.08)/1.05,0,1); im=Image.fromarray((255-215*g).astype(np.uint8)); return im.resize((2*half*s,76*s),Image.LANCZOS)
def sheet(items,f,cols=5,s=3,text=None):
    w=124*s+8;h=76*s+30; im=Image.new("L",(cols*w,(len(items)+cols-1)//cols*h),255); D=ImageDraw.Draw(im); F=ImageFont.truetype("arial.ttf",20)
    for k,(r,o,d) in enumerate(items):
        x,y=k%cols*w,k//cols*h; im.paste(crop(r,o,d,s=s),(x,y+24)); c=x+62*s; D.polygon([(c-6,y+14+10),(c+6,y+24),(c,y+34)],fill=0); D.polygon([(c-6,y+h-6),(c+6,y+h-6),(c,y+h-16)],fill=0)
        D.text((x+2,y+1),f"{k+1}"+("  "+text(o,d) if text else ""),fill=0,font=F)
    im.save(f)
