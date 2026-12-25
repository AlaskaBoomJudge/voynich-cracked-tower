import sys; sys.path.insert(0,"pixels")
from make import *
P=[(n,[w for l in L for w in l if w]) for n,L in pages]; P=[p for p in P if len(p[1])>=20]
def m(ps): return np.array([np.mean([col[w] for w in q],0) for q in ps])
M=m([q for _,q in P]); allw=[w for _,q in P for w in q]; al=[allw[i] for i in rng.permutation(len(allw))]; R=[];i=0
for _,q in P: R.append(al[i:i+len(q)]); i+=len(q)
Z=m(R); mu,sd=M.mean(0),M.std(0); f=lambda A:np.clip(128+55*(A-mu)/sd,0,255).astype(int)
c=20; s=58; rows=-(-len(P)//c); im=Image.new("RGB",(2*c*s+110,rows*s+150),(18,18,20)); d=ImageDraw.Draw(im); d.text((30,14),"One colour per page (average of its words, contrast turned up)",font=F(38),fill="white")
for k,(A,t) in enumerate(((f(M),"Voynich, pages in book order"),(f(Z),"Same words dealt out at random to the pages"))):
    X=30+k*(c*s+50); d.text((X,72),t,font=F(26),fill=(210,210,210))
    for i,a in enumerate(A):
        x,y=X+i%c*s,115+i//c*s; d.rectangle((x,y,x+s-3,y+s-3),fill=tuple(int(v) for v in a))
        if k==0: d.text((x+4,y+2),P[i][0][1:],font=F(13),fill="black" if sum(a)>380 else "white")
im.save("pixels/page_colours.png"); D=lambda A:np.linalg.norm((A[1:]-A[:-1])/sd,axis=1).mean(); r=[D(M[rng.permutation(len(M))]) for _ in range(500)]
print(len(P),"spread real/random",(M.std(0)/Z.std(0)).round(1),"neighbour step",D(M).round(2),"random order",np.mean(r).round(2),np.min(r).round(2))
