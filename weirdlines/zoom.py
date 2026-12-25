import sys; sys.path.insert(0,"weirdlines"); from crops import *
q=[strip("f111v",310,820,1015,1085),strip("f111v",740,1300,1025,1115),strip("f6v",290,1190,340,390),strip("f3v",310,1000,305,355),strip("f25r",195,1045,340,400),strip("f75v",250,1230,405,500)]
im=Image.new("RGB",(1500,sum(i.height+12 for i in q)),"white"); y=0
for i in q: im.paste(i,(0,y)); y+=i.height+12
im.save("weirdlines/scans3.jpg",quality=88)
