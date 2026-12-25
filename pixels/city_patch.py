t=open("pixels/surface.py",encoding="utf8").read()
if '"T":T' not in t:
    t=t.replace('D=json.dumps({','''from scipy.stats import hypergeom
KIND={"H":"plants","P":"jars and roots","B":"bathing","S":"star list","A":"sky charts","Z":"zodiac","C":"circles, map","T":"text only"}
T=[]; prev=None
for n,L in ALL:
    q=[w for l in L for w in l]
    if not q: continue
    m=meta.get(n,{}); c=Counter(q); N0=len(q); v=np.mean([f6[w] for w in q],0)
    rep=round(float(1-sum(1-hypergeom.pmf(0,N0,k,50) for k in c.values())/50),3) if N0>=50 else None
    T.append([n,KIND.get(m.get("I"),"other"),m.get("H","?"),m.get("L","?"),N0,[float(np.mean([col[w][k] for w in q])) for k in range(3)],[rep,round(min(1,N0/500),3),round(float(np.mean([cn[w]==1 for w in q])),3),round(float(np.mean([len(w) for w in q])),2)]])
print(Counter(x[1] for x in T),[x[0] for x in T if x[1]=="other"],Counter(x[2] for x in T)); r=sorted((x for x in T if x[6][0] is not None),key=lambda x:x[6][0]); print("repeats least",[(x[0],x[1],x[6][0]) for x in r[:6]],"most",[(x[0],x[1],x[6][0]) for x in r[-8:]])
for k in dict.fromkeys(x[1] for x in T): z=[x[6][0] for x in T if x[1]==k and x[6][0] is not None]; print(k,len(z),round(float(np.mean(z)),3) if z else "")
D=json.dumps({"T":T,''',1); open("pixels/surface.py","w",encoding="utf8").write(t)
h=open("pixels/surface_page.html",encoding="utf8").read()
def R(a,b):
    global h
    assert h.count(a)==1,(h.count(a),a); h=h.replace(a,b)
R('<option value="page">one page','<option value="city">the city of pages</option><option value="page">one page')
R('<label>Smooth <input','<label id="cl">Height <select id="ch"><option value="0">repeats itself</option><option value="1">how many words</option><option value="2">one-time words</option><option value="3">average word length</option></select></label><label id="kl">Colour <select id="cc"><option value="0">spelling</option><option value="1">scribe</option></select></label><label id="sl">Smooth <input')
R('</style>','.tag{position:fixed;left:0;top:0;font-size:12.5px;color:#fff;text-shadow:0 0 4px #000,0 0 4px #000;pointer-events:none;white-space:nowrap}#info{position:fixed;left:12px;top:104px;max-width:300px;background:#1b1b1fee;border:1px solid #45454d;border-radius:8px;padding:9px 11px;font-size:13.5px;display:none}#info button{margin-top:6px}</style>')
R('<div id="ui">','<div id="tags"></div><div id="info"></div><div id="ui">')
R('let ok;\n','''let ok,tiles=[],tags=[],Mx=null,pick=-1;
const SC={"1":[.93,.42,.65],"2":[.35,.8,.4],"3":[.3,.6,1],"4":[1,.75,.25],"5":[.75,.5,1],"?":[.55,.55,.55]};
function city(quad){const T=D.T,h=+$("ch").value,V=T.map(t=>t[6][h]),g=V.filter(v=>v!=null),lo=Math.min(...g),hi=Math.max(...g),mu=[0,1,2].map(q=>T.reduce((s,t)=>s+t[5][q],0)/T.length),sd=[0,1,2].map(q=>Math.sqrt(T.reduce((s,t)=>s+(t[5][q]-mu[q])**2,0)/T.length));
 const W=20;let x=0,y=0,rows=[],k0=null;tiles=[];const L=[];T.forEach((t,i)=>{if(t[1]!=k0){if(x+Math.min(3,1)>W-3&&x){x=0;y++}else if(x)x+=1;L.push([t[1],i]);k0=t[1]}if(x>=W){x=0;y++}tiles.push({i,x,y});x++});
 const H=y+1,S=2.1/Math.max(W,H*1.45),t0=+$("tall").value/10*.42;tags=[];
 tiles.forEach(o=>{const t=T[o.i],v=V[o.i],z=.012+(v==null?0:(v-lo)/(hi-lo+1e-9))*t0,k=+$("cc").value?(SC[t[2]]||SC["?"]):[0,1,2].map(q=>Math.max(.08,Math.min(1,.53+(t[5][q]-mu[q])/sd[q]*.2)));const x0=(o.x+.07-W/2)*S,x1=(o.x+.93-W/2)*S,y0=(o.y*1.45+.07-H*.72)*S,y1=y0+1.12*S;o.c=[(x0+x1)/2,z,(y0+y1)/2];
  const kk=o.i==pick?[1,1,1]:k;quad([x0,z,y0],[x1,z,y0],[x1,z,y1],[x0,z,y1],[0,1,0],kk);quad([x0,0,y1],[x1,0,y1],[x1,z,y1],[x0,z,y1],[0,0,1],kk);quad([x0,0,y0],[x1,0,y0],[x1,z,y0],[x0,z,y0],[0,0,-1],kk);quad([x0,0,y0],[x0,0,y1],[x0,z,y1],[x0,z,y0],[-1,0,0],kk);quad([x1,0,y0],[x1,0,y1],[x1,z,y1],[x1,z,y0],[1,0,0],kk)});
 $("tags").innerHTML="";L.forEach(([s,i],j)=>{const n=(j+1<L.length?L[j+1][1]:T.length)-i;if(n<4)return;const e=document.createElement("div");e.className="tag";e.textContent=s;$("tags").append(e);const o=tiles[i+Math.min(Math.floor(n/2),2)];tags.push([e,[o.c[0],o.c[1]+.05,o.c[2]]])});
 $("say").textContent="Each tower is one page, in book order from the back left. A gap means the pictures change. "+(+$("cc").value?"Colour = which scribe: 1 pink, 2 green, 3 blue, 4 orange, 5 violet, grey unknown. ":"Colour = the page's average spelling, contrast boosted. ")+["Tall = the page uses the same words over and over (judged on 50 words from every page, so long pages get no advantage; flat = too short to judge).","Tall = many words.","Tall = many words found nowhere else.","Tall = longer words."][h]+" Tap a tower."}
const proj=p=>{const m=Mx,w=m[3]*p[0]+m[7]*p[1]+m[11]*p[2]+m[15];return[(m[0]*p[0]+m[4]*p[1]+m[8]*p[2]+m[12])/w*.5+.5,.5-(m[1]*p[0]+m[5]*p[1]+m[9]*p[2]+m[13])/w*.5]};
function tap(X,Y){let b=1e9,j=-1;tiles.forEach(o=>{const q=proj(o.c),d=Math.hypot(q[0]*cv.clientWidth-X,q[1]*cv.clientHeight-Y);if(d<b){b=d;j=o.i}});pick=b<40?j:-1;show();build()}
function show(){const e=$("info");if(pick<0||$("map").value!="city"){e.style.display="none";return}const t=D.T[pick],r=t[6];e.style.display="block";e.textContent=t[0]+", "+t[1]+". Scribe "+t[2]+(t[3]!="?"?", style "+t[3]:"")+". "+t[4]+" words, "+Math.round(r[2]*100)+"% found nowhere else."+(r[0]!=null?" In 50 words, about "+Math.round(r[0]*50)+" are repeats.":" Too short to judge repeats.")+" ";const b=document.createElement("button");b.textContent="See its words";b.onclick=()=>{$("which").value=D.P.findIndex(p=>p[0]==t[0]);$("map").value="page";$("map").onchange()};e.append(document.createElement("br"),b)}
''')
R('let W,H,Z,C;\n','const ci=m=="city";["cl","kl"].forEach(i=>$(i).style.display=ci?"":"none");$("sl").style.display=ci?"none":"";if(ci)$("hl").style.display="none";$("tags").style.display=ci?"":"none";show();let W=1,H=1,Z=new Float32Array(1),C=new Float32Array(3);ok=ok||new Uint8Array(1);\n if(!ci){')
R(' [Z,C]=blur(Z,C,W,H,r);',' [Z,C]=blur(Z,C,W,H,r)}')
R(' if(r>1){let a',' if(!ci&&r>1){let a')
R(' if(m=="page"&&r==0||',' if(ci)city(quad);else if(m=="page"&&r==0||')
R('gl.uniformMatrix4fv(um,false,M);','Mx=M;if($("map").value=="city")tags.forEach(([e,p])=>{const q=proj(p);e.style.transform=`translate(${q[0]*w}px,${q[1]*h}px) translate(-50%,-100%)`});gl.uniformMatrix4fv(um,false,M);')
R('ptr.set(e.pointerId,[e.clientX,e.clientY])};cv.onpointerup=cv.onpointercancel=e=>ptr.delete(e.pointerId);','ptr.set(e.pointerId,[e.clientX,e.clientY]);dn=ptr.size==1?[e.clientX,e.clientY]:null};let dn=null;cv.onpointercancel=e=>ptr.delete(e.pointerId);cv.onpointerup=e=>{ptr.delete(e.pointerId);if(dn&&$("map").value=="city"&&Math.hypot(e.clientX-dn[0],e.clientY-dn[1])<6)tap(e.clientX,e.clientY)};')
R('["which","h","sm","tall"]','["which","h","sm","tall","ch","cc"]')
R('{page:0,book:6,like:2}','{city:0,page:0,book:6,like:2}')
R('let rx=.75,ry=.6','let rx=.8,ry=.35')
open("pixels/surface_page.html","w",encoding="utf8").write(h)
