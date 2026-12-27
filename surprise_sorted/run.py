"""Surprise map with sheets sorted, and: do the two leaves of a sheet share a surprise level? Leaf = unit, dealt inside groups."""
import sys,re; sys.path.insert(0,"tinyai"); from map import *
D=sorted(json.load(open("oneline/sheets.json")),key=lambda u:u["an"]); fl={n:[(t,e) for _,t,e in L] for n,L in j["PG"]}; rng=np.random.default_rng(1)
pk=lambda p:(int(re.match(r"f(\d+)",p)[1]),PG.index(p))
def words(p,plain):
    last=Counter()
    for i,q,*_ in R[p]: last[i]=max(last[i],q)
    return [sc(b) for i,q,w,b in R[p] if not plain or (0<q<last[i] and not fl[p][i][0])]
G=defaultdict(list)
for u in D: u["pages"]=sorted([p for p in u["pages"] if p in R],key=pk); G[u["g"]].append(u)
def test(us,plain,lab):
    leaf=[]; 
    for u in us:
        g=defaultdict(list)
        for p in u["pages"]: g[pk(p)[0]]+=words(p,plain)
        v=[np.mean(x) for x in g.values() if len(x)>=25]
        if len(v)==2: leaf.append((u["g"],v))
    def stat(L): return np.mean([abs(a-b) for _,(a,b) in L])
    obs=stat(leaf); sh=[]
    for _ in range(4000):
        t=[]
        for g in {g for g,_ in leaf}:
            x=[y for h,v in leaf if h==g for y in v]; x=rng.permutation(x); t+=[(g,(x[2*i],x[2*i+1])) for i in range(len(x)//2)]
        sh.append(stat(t))
    print(f"  {lab:26s} {len(leaf):2d} sheets: halves {obs:.3f} apart, dealt {np.mean(sh):.3f}, p {np.mean(np.array(sh)<=obs+1e-12):.4f}")
for plain in (0,1):
    print("MIDDLE WORDS, no paragraph top lines" if plain else "ALL WORDS")
    for g,us in G.items():
        x=[y for u in us for p in u["pages"] for y in words(p,plain)]; m=[np.mean([y for p in u["pages"] for y in words(p,plain)]) for u in us]
        r=np.corrcoef([u["an"] for u in us],m)[0,1] if len(us)>3 else np.nan
        print(f"  {g:12s} {len(us):2d} sheets {len(x):5d} words: mean {np.mean(x):.3f}, sheets {min(m):.3f} to {max(m):.3f}, with place on line r {r:+.2f}")
    a=[np.mean([y for p in u["pages"] for y in words(p,plain)]) for u in G["A-plants"]]; b=[np.mean([y for p in u["pages"] for y in words(p,plain)]) for u in G["B-plants"]]
    al=np.array(a+b); o=np.mean(a)-np.mean(b); s=[(lambda z:z[:len(a)].mean()-z[len(a):].mean())(rng.permutation(al)) for _ in range(10000)]
    print(f"  plants A minus B {o:+.3f}, p {np.mean(np.abs(s)>=abs(o)):.4f}")
    test(D,plain,"all, inside groups")
    for g in G:
        if len(G[g])>=5: test(G[g],plain,g)
W=2160; cw=ch=10; x0=36; im=Image.new("RGB",(W,30000),bg); d=ImageDraw.Draw(im)
d.text((36,24),"The surprise map, sheets sorted by spelling",font=F(56,1),fill=ink)
for k,t in enumerate(("Each box is one word. Darker red = the tiny AI did not see it coming.","Pages of one folded sheet share a gray frame.","Sorted by likeness, not by date. Short sheets, zodiac and labels left out.")): d.text((36,104+k*42),t,font=F(32),fill=mut)
legend(d,200,244,420); y=310; prev=None; x=x0; rowh=0
CA,CB=(200,70,130),(40,140,70)
for u in D:
    s=u["g"][0]
    if s!=prev: 
        y+=rowh+(24 if prev else 0); d.text((36,y),"STYLE "+s,font=F(46,1),fill=CA if s=="A" else CB); y+=70; x=x0; rowh=0; prev=s
    B=[(p,(max(max(q for _,q,_,_ in R[p])+1,6))*cw,(max(i for i,*_ in R[p])+1)*ch) for p in u["pages"]]
    w=sum(b for _,b,_ in B)+14*(len(B)-1)+16; h=max(c for *_,c in B)+42
    if x+w>W-36: x=x0; y+=rowh+16; rowh=0
    d.rounded_rectangle((x,y,x+w,y+h),6,outline=(195,195,192),width=2); xx=x+8
    for p,b,c in B:
        d.text((xx,y+5),p,font=F(19),fill=mut)
        for i,q,_,z in R[p]: a,e=xx+q*cw,y+34+i*ch; d.rectangle((a,e,a+cw-2,e+ch-2),fill=col(sc(z)))
        xx+=b+14
    x+=w+14; rowh=max(rowh,h)
im=im.crop((0,0,W,y+rowh+36)); im.save("surprise_sorted/surprise_map_sorted.png"); print(im.size)
