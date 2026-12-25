"""Word maps: guide Latin, disguised Latin laid over it, and the Voynich. 2-D pictures of 25-number embeddings (stress layout)."""
from embmatch import *
from voyrun import vtext
from labels import LAB as WL
MORE=dict(g='quoque minus magis iam primum pro ita ubi atque tamen etiam enim nam ergo sed neque nec non quam qui quae quod quem hoc haec id ea se quidam ne sic si ut ac aut et uel per ad cum in ex de ab a ante deinde quia quoniam autem quo',v='habent sit debet est esse sunt',o='terra parte usus')
MK={w:k for k,x in MORE.items() for w in x.split()}
from PIL import Image,ImageDraw,ImageFont
F=lambda n,b=0:ImageFont.truetype("C:/Windows/Fonts/"+("seguisb.ttf" if b else "segoeui.ttf"),n)
INK="#191919";SEC="#666666";COL={"g":"#257de0","v":"#f47230","o":"#00b894",None:"#9c9c9c"}
def lay(D,X0,it=400):
    X=X0.copy(); W=1/np.maximum(D,.3)**2; np.fill_diagonal(W,0); V=np.diag(W.sum(1))-W; Vi=np.linalg.pinv(V)
    for _ in range(it): d=np.sqrt(((X[:,None]-X[None])**2).sum(2))+1e-9; B=-W*D/d; np.fill_diagonal(B,0); np.fill_diagonal(B,-B.sum(1)); X=Vi@B@X
    return X
def dist(X): Z=X/np.linalg.norm(X,axis=1,keepdims=True); return np.sqrt(np.maximum(2-2*Z@Z.T,0))
def flat(X):
    D=dist(X); J=np.eye(len(D))-1/len(D); w,v=np.linalg.eigh(-.5*J@D**2@J); return lay(D,v[:,-2:]*np.sqrt(np.maximum(w[-2:],1e-6)))
def onto(X,Y):
    X=X-X.mean(0); Y=Y-Y.mean(0); u,s,vt=np.linalg.svd(X.T@Y); return X@(u@vt)*(s.sum()/(X**2).sum())+0
def panel(d,box,X,labels,cols,title,sub,fs=30):
    x0,y0,x1,y1=box; d.text((x0,y0),title,font=F(44,1),fill=INK); d.text((x0,y0+58),sub,font=F(30),fill=SEC); y0+=125; lo,hi=X.min(0),X.max(0); m=46; P=np.c_[x0+m+(X[:,0]-lo[0])/(hi[0]-lo[0])*(x1-x0-2*m-110),y0+m+(X[:,1]-lo[1])/(hi[1]-lo[1])*(y1-y0-2*m)]; d.rounded_rectangle((x0,y0,x1,y1),18,outline="#dddddd",width=2)
    used=[(px-12,py-12,px+12,py+12) for px,py in P]
    for i,(px,py) in enumerate(P): d.ellipse((px-11,py-11,px+11,py+11),fill=COL[cols[i]],outline="#ffffff",width=2)
    miss=0
    for i,(px,py) in enumerate(P):
        f=F(fs); w=d.textlength(labels[i],font=f); h=fs
        for dx,dy in((15,-h*.65),(-15-w,-h*.65),(-w/2,-h-15),(-w/2,9),(12,-h-8),(12,6),(-w-12,-h-8),(-w-12,6)):
            b=(px+dx,py+dy+4,px+dx+w,py+dy+h+4)
            if b[0]<x0+6 or b[2]>x1-6 or b[1]<y0+4 or b[3]>y1-6: continue
            if all(b[2]<u[0] or b[0]>u[2] or b[3]<u[1] or b[1]>u[3] for u in used): d.text((px+dx,py+dy),labels[i],font=f,fill=INK); used.append(b); break
        else: miss+=1
    return miss
def legend(d,x,y,items):
    for c,t in items: d.ellipse((x,y+10,x+24,y+34),fill=COL[c]); d.text((x+36,y),t,font=F(30),fill=INK); x+=60+d.textlength(t,font=F(30))+24
if __name__=="__main__":
    kind=lambda w:MK.get(w) or {"F":"g","V":"v"}.get(WL.get(w),"o" if WL.get(w) else None)
    g=pl()+P("celsus*.tess")+ISI(); s,k=disguise(cut(P("columella*.tess"),38000),7); T,X=emb(s,60,25); G,Y=emb(g,220,25)
    with Pool(6) as p: R=full(S(s,130),S(g,220),p,islands=6)
    gn=S(g,220).names; ans={x:gn[j] for x,j in zip(S(s,130).names,R[0][1])}; ix=[G.names.index(ans[x]) for x in T.names]; right=[ans[x]==k[x] for x in T.names]; YY=flat(Y[ix]); XX=onto(flat(X),YY)
    # also a mirror image is allowed by onto (u@vt may reflect)
    D1,D2=dist(X),dist(Y[ix]); o=np.triu_indices(60,1); print("right",sum(right),"of 60; true maps' closeness agrees r",round(np.corrcoef(D1[o],D2[o])[0,1],2))
    im=Image.new("RGB",(1500,2420),"#ffffff"); d=ImageDraw.Draw(im); W=60
    d.text((W,40),"Two word maps, laid over each other",font=F(56,1),fill=INK); d.text((W,118),"Words sit close together when they keep the same company in the text.",font=F(32),fill=SEC); legend(d,W,178,[("g","small grammar words"),("v","verbs"),("o","things"),(None,"not labelled")])
    a=panel(d,(W,260,1440,1270),YY,[ans[x] for x in T.names],[kind(ans[x]) for x in T.names],"Normal Latin (known books)","The 60 partner words the matcher chose")
    b=panel(d,(W,1310,1440,2300),XX,[("" if r else "✗ ").replace("✗","x")+x[:5] for x,r in zip(T.names,right)],[kind(ans[x]) for x in T.names],"Disguised Latin (Columella, words turned into numbers)",f"Colours come from the matcher's guess. x marks a wrong guess ({60-sum(right)} of 60)")
    d.text((W,2335),"Flat pictures of maps with 25 directions, so distances are only roughly right.",font=F(28),fill=SEC); im.save("figures/latin_maps.png"); print("labels dropped",a,b)
    # Voynich
    v=vtext("ZL","23"); T,X=emb(v,70,25); n=[w.replace("C","ch").replace("S","sh").replace("K","ckh").replace("T","cth") for w in T.names]; D=dist(X); o=np.triu_indices(len(n),1); same={nm:np.array([[f(a)==f(b) for b in n] for a in n])[o] for nm,f in(("first two signs",lambda w:w[:2]),("last sign",lambda w:w[-1]),("last two signs",lambda w:w[-2:]))}
    for nm,q in same.items(): print("Voynich closeness: distance when same",nm,round(D[o][q].mean(),2),"else",round(D[o][~q].mean(),2))
    c=lambda w:"g" if w[:2]=="qo" else "v" if w[:2] in("ch","sh") else "o" if w[0] in"oa" else None
    im=Image.new("RGB",(1500,1430),"#ffffff"); d=ImageDraw.Draw(im); d.text((W,40),"The Voynich's own word map",font=F(56,1),fill=INK); d.text((W,118),"The 70 commonest words of scribes 2 and 3, placed by the company they keep.",font=F(32),fill=SEC); legend(d,W,178,[("g","starts with qo"),("v","starts with ch or sh"),("o","starts with o or a"),(None,"other")]); e=panel(d,(W,170,1440,1320),flat(X),n,[c(w) for w in n],"","Spellings are in the usual alphabet (EVA)",28); d.text((W,1350),"A flat picture of a map with 25 directions, so distances are only roughly right.",font=F(28),fill=SEC); im.save("figures/voynich_map.png"); print("dropped",e)
