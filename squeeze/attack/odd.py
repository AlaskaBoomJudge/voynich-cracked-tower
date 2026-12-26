from groups import *
from PIL import ImageDraw
from scipy import stats
A,P=load(); S={(r["p"],r["line"]):r["G"].astype(np.float32) for r in pickle.load(open("squeeze/attack/strips.pkl","rb"))}
C,E=pickle.load(open("squeeze/checked.pkl","rb")); X=[d for d in C if d["grp"]=="a" and (d["g"]<.04 or d["g"]>.45)]
im=Image.new("L",(1640,260*((len(X)+1)//2)),255); D=ImageDraw.Draw(im)
for k,d in enumerate(X):
    o=A[d["li"]]; G=np.pad(S[d["p"],o["line"]],((0,0),(140,140))); x=int((o["en"][d["j"]]+o["st"][d["j"]+1])/2)+140; g=np.clip(G[UP-42:UP+34,x-134:x+134]/max(o["hi"],.08),0,1); u,v=k%2*820,k//2*260
    im.paste(Image.fromarray((255-215*g).astype(np.uint8)).resize((804,228)),(u,v+24)); D.text((u+4,v+6),f"{d['p']}.{d['loc']} {un(d['head'])} ^ {un(d['tail'])}  gap {d['g']:.2f}",fill=0); D.line([u+402,v+24,u+402,v+40],fill=0,width=4)
im.save("squeeze/attack/_odd.png")
print(len(X)); print("chance of so many joined, if the mid-line rate 1.6% held: 14 of 230",stats.binom.sf(13,230,.016),"7 of 177",stats.binom.sf(6,177,.016))
sys.path.insert(0,"squeeze/attack"); from my_scores import S as MY
q=json.load(open("squeeze/attack/keys.json")); K={tuple(k) for k in json.load(open("squeeze/eye_keys.json"))["where"]}; c={(d["p"],d["loc"],d["j"]) for d in C}
z=[((P[i]["p"],P[i]["loc"],P[i]["j"]) in c,MY[k]=="X" or k+1==186,g) for k,(i,g) in enumerate(q) if (P[i]["p"],P[i]["loc"],P[i]["j"]) in K]; print("maker kept, I reject:",Counter(z)); print("new to the maker's eye check:",Counter(g for i,g in q if (P[i]["p"],P[i]["loc"],P[i]["j"]) not in K))
U0=[(P[i]["g"],MY[k]) for k,(i,g) in enumerate(q) if g=="a" and MY[k]=="2"]; print("my clear a",U0)
