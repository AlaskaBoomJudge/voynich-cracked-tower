from PIL import Image
D="data/raw/beinecke_half/"; im=Image.new("RGB",(1400,520),"white")
for i,(p,b) in enumerate([("f58r",(290,60,400,170)),("f58r",(170,590,310,720)),("f58r",(190,880,310,1000)),("f58v",(410,35,520,145)),("f111r",(70,80,180,190)),("f111r",(80,320,190,430)),("f103r",(50,100,170,220)),("f113r",(40,80,200,240))]): im.paste(Image.open(D+p+".jpg").convert("RGB").crop(b).resize((340,250)),(i%4*350,i//4*260))
im.save("leaf58/stars_check.png")
