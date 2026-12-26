"""Fresh random crops. Blind sheets: only the sign before and the sign after the gap (rest blanked), so a line end cannot be recognized. No group, no value shown."""
import sys; exec(open('squeeze/tune.py',encoding='utf8').read().split('if __name__')[0].replace('squeeze/strips.pkl','squeeze/attack/strips.pkl'))
from PIL import ImageDraw,ImageFont
S={k:v.astype(np.float32) for k,v in S.items()}
A,P=load(); rng=np.random.default_rng(77)
ok=[i for i in rng.permutation(len(P))[:4000] if (P[i]["p"],A[P[i]["li"]]["line"]) in S]; e=[abs(gapof(S[P[i]["p"],A[P[i]["li"]]["line"]],A[P[i]["li"]],P[i]["j"],0,6,.55,2,"cr")-P[i]["g"]) for i in ok]
print("strip check: share of 4000 gaps reproduced within 0.05:",np.mean(np.array(e)<.05).round(3))
ln=lambda d:len(A[d["li"]]["W"][d["q"]+1][0]) if d["cut"] and d["q"]+1<d["n"] else len(d.get("tail",""))
G=defaultdict(list)
for i,d in enumerate(P):
    g=d["grp"]
    if g=="f" and d["c"] in "yn" and d["q"]>0: g="f_last" if d["q"]==d["n"]-2 else "f_mid"
    if g=="c" and ln(d)<=2: g="c_short"
    G[g].append(i)
print({g:len(G[g]) for g in("a","d","d2","b","c","c_short","f_last","f_mid")})
def fmt(i): o=A[P[i]["li"]]; return o,S[P[i]["p"],o["line"]]
import collections
if __name__=="__main__":
    na=Counter((P[i]["c"],P[i]["nx"]) for i in G["a"]); q=[]
    for g,n in(("a",70),("d",45),("d2",20),("c",25),("c_short",30),("b",30),("f_last",20)):
        v=G[g]
        if g in("c","b","d2"): w=np.array([na[(P[i]["c"],P[i]["nx"])] for i in v],float); cn=Counter((P[i]["c"],P[i]["nx"]) for i in v); w=w/np.array([cn[(P[i]["c"],P[i]["nx"])] for i in v]); s=rng.choice(len(v),min(n,(w>0).sum()),replace=False,p=w/w.sum())
        else: s=rng.permutation(len(v))[:n]
        q+=[(int(v[k]),g) for k in s]
    q=[q[i] for i in rng.permutation(len(q))]; s=4; H=62; F=ImageFont.truetype("arial.ttf",18)
    for named in(0,1):
        per=60 if not named else 40; cols=10 if not named else 4; hw=30 if not named else 95; cw=2*hw*s//(1 if not named else 2)+8; sc=s if not named else 2; ch=76*sc+24
        for k in range(0,len(q),per):
            B=q[k:k+per]; im=Image.new("L",(cols*cw,-(-len(B)//cols)*ch),255); D=ImageDraw.Draw(im)
            for m,(i,g) in enumerate(B):
                d=P[i]; o,X=fmt(i); j=d["j"]; x=int((o["cen"][j]+o["cen"][j+1])/2) if "cen" in o else int(((o["st"][j]+o["en"][j])/2+(o["st"][j+1]+o["en"][j+1])/2)/2)
                Y=np.pad(X,((0,0),(120,120))).copy(); 
                if not named: a=int(o["st"][j])+120-3; b=int(o["en"][j+1])+120+3; Y[:,:a]=0; Y[:,b:]=0
                c=np.clip(Y[UP-42:UP+34,x+120-hw:x+120+hw]/max(o["hi"],.08)/1.05,0,1); c=Image.fromarray((255-215*c).astype(np.uint8)).resize((2*hw*sc,76*sc),Image.LANCZOS); u,v=m%cols*cw,m//cols*ch; im.paste(c,(u,v+22)); D.rectangle([u,v,u+cw-2,v+ch-2],outline=170)
                t=str(k+m+1)
                if named: t+="  "+un(o["w"][max(0,j-7):j+1])+" ^ "+un(o["w"][j+1:j+7]); cx=u+hw*sc; D.polygon([(cx-5,v+22),(cx+5,v+22),(cx,v+31)],fill=0)
                D.text((u+3,v+2),t,fill=0,font=F)
            im.save(f"squeeze/attack/_{'named' if named else 'blind'}_{k//per+1}.png")
    json.dump(q,open("squeeze/attack/keys.json","w")); print(len(q))
