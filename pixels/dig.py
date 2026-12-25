import sys; sys.path.insert(0,"pixels")
from make import *
raw=open("data/raw/zl/ZL3b-n.txt",encoding="utf8",errors="replace").read()
meta={m[1]:dict(re.findall(r"\$(\w)=(\w)",m[2])) for m in re.finditer(r"(?m)^<(f[^.>,\s]+)>\s*<!([^>]*)>",raw)}
# paragraph text only, with paragraph starts/ends
PG=[];cur=None
for l in raw.split("\n"):
    m=re.match(r"<(f[^.>,\s]+)>",l)
    if m: cur=(m[1],[]); PG.append(cur); continue
    m=re.match(r"<f[^>]*?,[@+*=&~/!]*(P\w*)[^>]*>\s*(.*)",l)
    if not m: continue
    t=m[2]; top="<%>" in t; end="<$>" in t; t=re.sub(r"<->",".",t); t=re.sub(r"<[^>]*>","",t); t=re.sub(r"\[([^:\]]*):[^\]]*\]",r"\1",t); t=re.sub(r"@\d+;","?",t); t=re.sub(r"[{}']","",t); q=[join(x) for x in re.split(r"[.,\s]+",t) if x]
    if q: cur[1].append((q,top,end))
PG=[p for p in PG if sum(len(l[0]) for l in p[1])>=30]
def rd(f): return [w for l in open(f,encoding="utf8") for w in l.split()]
def pour(P,src): # same page shapes, other words
    o=[];i=0
    for n,L in P:
        q=[]
        for l in L: q.append(([src[(i+j)%len(src)] for j in range(len(l[0]))],)+l[1:]); i+=len(l[0])
        o.append((n,q))
    return o
def grid(P,c):
    G=[]
    for n,L in P:
        w=max(len(l[0]) for l in L); A=np.full((len(L),w,3),np.nan)
        for r,l in enumerate(L): A[r,:len(l[0])]=[c[x] for x in l[0]]
        G.append((A-np.nanmean(A,(0,1)))/60)
    return G
def offs(G,Y=6,X=6,K=20):
    """mean product of page-centred colours at each offset, minus the same after shuffling words inside each page"""
    def one(G):
        S=np.zeros((Y+1,2*X+1)); N=S.copy()
        for A in G:
            h,w,_=A.shape
            for dy in range(min(Y+1,h)):
                for dx in range(-X,X+1):
                    if dy==0 and dx<=0 or abs(dx)>=w: continue
                    a=A[:h-dy,max(0,-dx):w-max(0,dx)]; b=A[dy:,max(0,dx):w-max(0,-dx)]; p=(a*b).mean(2); m=~np.isnan(p); S[dy,dx+X]+=p[m].sum(); N[dy,dx+X]+=m.sum()
        return S/np.maximum(N,1)
    v=np.mean([np.nanmean(A**2) for A in G]); t=one(G); R=[]
    for _ in range(K):
        H=[]
        for A in G: B=A.copy(); m=~np.isnan(A[:,:,0]); q=A[m]; B[m]=q[rng.permutation(len(q))]; H.append(B)
        R.append(one(H))
    R=np.array(R); return (t-R.mean(0))/v,(t-R.mean(0))/np.maximum(R.std(0),1e-9)
sel=lambda h:[p for p in PG if meta.get(p[0],{}).get("H","") in tuple(h)]
cv,_=colours([w for _,L in PG for l in L for w in l[0]])
if __name__=="__main__":
    print(len(PG),Counter(meta[p[0]].get("H") for p in PG),list(meta.items())[:2])
    T={"Voynich, scribe 1":(sel("1"),cv),"Voynich, scribe 2":(sel("2"),cv),"Voynich, scribe 3":(sel("3"),cv)}
    B=sel("3")
    for n,f in(("Join-only look-alike","seam_ZL_23_1"),("Copying machine","selfcopy_1"),("Naibbe cipher","naibbe"),("Latin herbal","latin_clean"),("German","german_clean")):
        s=[join(x) for x in rd(f"recut/texts/{f}.txt")] ; T[n]=(pour(B,s),colours(s)[0])
    O={}
    for n,(P,c) in T.items():
        r,z=offs(grid(P,c)); O[n]=(r,z); print(n,"\n  same line +1..+6:",(100*r[0,7:]).round(1),"z",z[0,7:].round(1)); [print("  line +%d, columns -3..+3:"%d,(100*r[d,3:10]).round(1),"z at 0: %.1f"%z[d,6]) for d in(1,2,3,6)]
    np.save("pixels/offsets.npy",np.array([O[n][0] for n in O]))
    # picture of offset maps
    c=34; W=13*c; im=Image.new("RGB",(4*(W+40)+40,2*(7*c+95)+180),"white"); d=ImageDraw.Draw(im); d.text((40,14),"Which neighbours have a matching colour?",font=F(36),fill="black"); d.text((40,64),"The black square is a word. Columns = words to the left or right, rows = lines below. Blue = more alike than a shuffled page, orange = less alike.",font=F(22),fill=(70,70,70))
    def pal(v,m=.06):
        v=max(-1,min(1,v/m)); e=(42,95,190) if v>0 else (214,96,20); a=abs(v); return tuple(int(240+(x-240)*a) for x in e)
    for i,(n,(r,z)) in enumerate(O.items()):
        X=40+i%4*(W+40); Yy=120+i//4*(7*c+95); d.text((X,Yy),n,font=F(24),fill="black")
        for y in range(7):
            for x in range(13):
                bx=(X+x*c,Yy+38+y*c,X+x*c+c-3,Yy+38+y*c+c-3)
                if y==0 and x<6: continue
                d.rectangle(bx,fill="black" if (y,x)==(0,6) else pal(r[y,x]))
    im.save("pixels/neighbours.png")
    # average page: position in line (tenths) by line of paragraph
    im=Image.new("RGB",(1500,3*250+130),(18,18,20)); d=ImageDraw.Draw(im); d.text((30,14),"The average paragraph, in colour (contrast turned up)",font=F(36),fill="white")
    allM=np.array([cv[w] for _,L in PG for l in L for w in l[0]],float); 
    for i,h in enumerate("123"):
        P=sel(h); S=np.zeros((6,12,3)); N=np.zeros((6,12,1))
        for n,L in P:
            mu=np.mean([cv[w] for l in L for w in l[0]],0); k=0
            for q,top,end in L:
                k=0 if top else k+1; row=5 if end and not top else min(k,4)
                if len(q)<5: continue
                for j,w in enumerate(q): x=0 if j==0 else 11 if j==len(q)-1 else 1 if j==1 else 10 if j==len(q)-2 else 2+int(8*(j-2)/max(1,len(q)-4)); S[row,x]+=np.array(cv[w])-mu; N[row,x]+=1
        A=S/np.maximum(N,1); y0=100+i*250; d.text((30,y0),f"Scribe {h}",font=F(26),fill="white")
        for r in range(6):
            d.text((160,y0+r*36+2),("top line","2nd","3rd","4th","later","last line")[r],font=F(20),fill=(200,200,200))
            for x in range(12):
                X=290+x*96; d.rectangle((X,y0+r*36,X+94,y0+r*36+34),fill=tuple(int(v) for v in np.clip(128+3*A[r,x],0,255)))
        print("scribe",h,"first word",A[2:5,0].mean(0).round(0),"second",A[2:5,1].mean(0).round(0),"middle",A[2:5,3:9].mean((0,1)).round(0),"last",A[2:5,11].mean(0).round(0))
    im.save("pixels/average_paragraph.png")
