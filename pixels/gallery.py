import sys,colorsys; sys.path.insert(0,"pixels")
from cliff2 import *
F=lambda n:ImageFont.truetype("C:/Windows/Fonts/segoeui.ttf",n)
O="pixels/gallery/"; BG=(18,18,20); ALL=[(n,[[w for w in l if w] for l in L]) for n,L in pages]
def ramp(t,stops):
    t=max(0,min(.9999,t))*(len(stops)-1); i=int(t); a=t-i; return tuple(int(x+(y-x)*a) for x,y in zip(stops[i],stops[i+1]))
FIRE=[(14,14,24),(70,20,95),(190,50,70),(250,150,40),(255,250,190)]; ICE=[(16,18,30),(25,60,120),(40,140,190),(150,225,220),(245,255,250)]
def head(d,t,s): d.text((30,16),t,font=F(40),fill="white"); d.text((30,70),s,font=F(23),fill=(195,195,200))
def tiles(name,title,sub,cell,u=8,W=2500,unit="word",skip=lambda n:False,crop=None):
    """cell(page index,line index,item index,item) -> colour"""
    im=Image.new("RGB",(W,9000),BG); d=ImageDraw.Draw(im); head(d,title,sub); x,y,h=30,125,0
    for i,(n,L) in enumerate(ALL):
        L=[(r,l) for r,l in enumerate(L) if len(l)>=3] 
        if len(L)<3 or skip(n): continue
        R=[(r,l if unit=="word" else [c for w in l for c in list(w)+[" "]][:75]) for r,l in L]; R=[(r,l[:22] if unit=="word" else l) for r,l in R]; bw=max(max(len(l) for _,l in R)*u,60)
        if x+bw>W-30: x=30; y+=h+38; h=0
        d.text((x,y),n,font=F(16),fill=(150,150,155))
        for k,(r,l) in enumerate(R):
            for c,q in enumerate(l):
                v=cell(i,r,c,q)
                if v: d.rectangle((x+c*u,y+22+k*u,x+c*u+u-1,y+22+k*u+u-1),fill=v)
        x+=bw+18; h=max(h,22+len(R)*u)
    im=im.crop((0,0,W,y+h+30)); im.save(O+name+".png"); print(name,im.size,flush=True)
# 1 letters
HUE={"o":.08,"a":.13,"y":.0,"e":.33,"i":.55,"n":.6,"C":.42,"S":.47,"d":.92,"l":.75,"r":.7,"q":.83,"k":.17,"t":.2,"p":.22,"f":.24,"T":.19,"K":.18,"P":.23,"s":.5,"m":.65}
LC={k:tuple(int(255*v) for v in colorsys.hsv_to_rgb(h,.8,.95 if k not in "in" else .75)) for k,h in HUE.items()}
tiles("01_letters","Every letter is a dot","Red/orange = o a y.  Yellow = tall gallows letters.  Green = e, ch, sh.  Blue = i n r l.  Pink = d q.  Black = spaces.",lambda i,r,c,q:LC.get(q),u=4,unit="letter")
# 2 length
tiles("02_word_length","Word length only","Dark = 1 letter, bright = 8 or more. Everything else is thrown away.",lambda i,r,c,w:ramp((len(w)-1)/7,ICE))
# 3 rarity
cn=Counter(V); tiles("03_rarity","Common words dark, rare words bright","Brightest = this word is used once in the whole book.",lambda i,r,c,w:ramp(1-np.log(cn[w])/np.log(cn.most_common(1)[0][1]),FIRE))
# 4 echo
last={}; seen={}; pos=0
for i,(n,L) in enumerate(ALL):
    for r,l in enumerate(L):
        for c,w in enumerate(l): seen[i,r,c]=pos-last[w] if w in last else None; last[w]=pos; pos+=1
tiles("04_echo","Echoes: how recently was this word last written?","White = just a moment ago.  Red = within a few pages.  Dark = long ago.  Blue = never seen before.",lambda i,r,c,w:(45,110,220) if seen[i,r,c] is None else ramp(1-np.log(max(1,seen[i,r,c]))/np.log(6000),FIRE))
# 5 difference from previous / above
def ed(a,b):
    p=list(range(len(b)+1))
    for i,x in enumerate(a,1):
        q=[i]
        for j,y in enumerate(b,1): q.append(min(p[j]+1,q[-1]+1,p[j-1]+(x!=y)))
        p=q
    return p[-1]/max(len(a),len(b))
def left(i,r,c,w): return ramp(1-ed(w,ALL[i][1][r][c-1]),ICE) if c else (60,60,64)
def above(i,r,c,w):
    q=ALL[i][1][r-1] if r else []; b=[ed(w,z) for z in q[max(0,c-1):c+2]]; return ramp(1-min(b),FIRE) if b else (60,60,64)
tiles("05_difference_left","Difference: how like the word before it?","White = the same word again.  Dark = nothing in common.  Grey = first in line.",left)
tiles("06_difference_above","Difference: how like the words just above it?","White = the same word is right above (or one place aside).  Dark = nothing in common.",above)
# 7 families
fam=[("qo-",lambda w:w[:2]=="qo",(235,70,170)),("-dy",lambda w:w[-2:]=="dy",(80,215,90)),("-aiin -ain",lambda w:w[-3:]=="ain" or w[-4:]=="aiin",(70,150,255)),("-ol -or",lambda w:w[-2:] in("ol","or"),(255,190,40)),("ch- sh-",lambda w:w[0] in "CS",(60,215,205)),("-m",lambda w:w[-1]=="m",(255,85,60))]
N=198;k=4;im=Image.new("RGB",(3*(N*k+30)+30,2*(N*k+60)+120),BG); d=ImageDraw.Draw(im); head(d,"Six word families, one at a time","The whole book as one ribbon, left to right and top to bottom. A dot lights up where the family appears.")
for i,(n,g,c) in enumerate(fam):
    a=np.full((N*N,3),(26,26,30),np.uint8); a[:len(V)][[g(w) for w in V]]=c; x=30+i%3*(N*k+30); y=120+i//3*(N*k+60); d.text((x,y),f"{n}   {100*np.mean([g(w) for w in V]):.0f}% of words",font=F(28),fill=c); im.paste(Image.fromarray(a.reshape(N,N,3)).resize((N*k,N*k),0),(x,y+40))
im.save(O+"07_families.png")
# 8 page by page likeness
Q=[(n,[w for l in L for w in l]) for n,L in ALL]; Q=[q for q in Q if len(q[1])>=30]; X=np.array([np.mean([f6[w] for w in q],0) for _,q in Q])
def sim(X): X=X-X.mean(0); X=X/np.linalg.norm(X,axis=1,keepdims=True); return X@X.T
M=sim(X); k=8; m=len(M); sh=[V[i] for i in rng.permutation(len(V))]; y=[];i=0
for _,q in Q: y.append(np.mean([f6[w] for w in sh[i:i+len(q)]],0)); i+=len(q)
im=Image.new("RGB",(2*m*k//1+150,m*k+230),BG); d=ImageDraw.Draw(im); head(d,"Every page against every other page","Bright = the two pages are spelled alike. The diagonal is each page with itself. Blocks are groups of pages that belong together. Right: the same words dealt out at random.")
for j,A in enumerate((M,sim(np.array(y)))): im.paste(Image.fromarray(np.array([[ramp((v+.45)/1.2,FIRE) for v in r] for r in A],np.uint8)).resize((m*k,m*k),0),(90+j*(m*k+30),130))
lab=[(0,"plants"),([n for n,_ in Q].index("f67r1") if "f67r1" in [n for n,_ in Q] else 0,"stars, zodiac"),([n for n,_ in Q].index("f75r"),"bathing"),([n for n,_ in Q].index("f87r"),"plants, jars"),([n for n,_ in Q].index("f103r"),"star list")]
for a,t in lab: d.text((94+a*k,130+m*k+8),t,font=F(22),fill="white"); d.line((90,130+a*k,80,130+a*k),fill="white",width=3); d.line((90+a*k,130+m*k,90+a*k,140+m*k),fill="white",width=3)
im.save(O+"08_page_by_page.png"); print("matrix",m)
# 9 spiral
S=2000; im=Image.new("RGB",(S,S+110),BG); d=ImageDraw.Draw(im); head(d,"The whole book as a spiral","One dot per word, starting in the middle. Colours as in the first picture.")
for i,w in enumerate(V): r=4.75*np.sqrt(i+20); a=2*np.pi*np.sqrt(i/np.pi)*1.0; x=S/2+r*np.cos(a); y=S/2+110+r*np.sin(a); d.ellipse((x-3.4,y-3.4,x+3.4,y+3.4),fill=col[w])
im.save(O+"09_spiral.png")
# 10 letter follows letter, against Latin
def mat(W,A): 
    c=Counter((a,b) for w in W for a,b in zip("^"+w,w+"$")); return np.array([[c[a,b] for b in A[1:]+"$"] for a in A],float)
im=Image.new("RGB",(1900,1080),BG); d=ImageDraw.Draw(im); head(d,"Which letter follows which?","Row = this letter, column = the next one. ^ is the start of a word, $ is the end. Bright = nearly always. The Voynich is much stricter.")
lat=rd("recut/texts/latin_clean.txt")
for j,(t,W,A) in enumerate((("Voynich","" or V,"^qoCSTKktpfeadlrsinmy"),("Latin herbal",lat,"^abcdefghilmnopqrstux"))):
    Z=mat(W,A); Z/=np.maximum(1,Z.sum(1,keepdims=True)); c=40; x0=90+j*930; d.text((x0,115),t,font=F(28),fill="white")
    for a in range(len(A)):
        d.text((x0-24,190+a*c),A[a],font=F(24),fill="white")
        for b in range(len(A)): d.rectangle((x0+b*c,190+a*c,x0+b*c+c-3,190+a*c+c-3),fill=ramp(Z[a,b]**.6,ICE)); a or d.text((x0+b*c+10,155),(A[1:]+"$")[b],font=F(24),fill="white")
im.save(O+"10_letter_follows_letter.png")
