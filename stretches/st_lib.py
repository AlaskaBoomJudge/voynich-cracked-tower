"""Texts, guides, controls and scores for the stretch study. Rules: PROTOCOL.md"""
from st_base import *
sys.path[:0]=[os.path.join(GD,"..",x) for x in("alphabets","units","fillers","spellings","assumptions","oddwords","lists")]
import odd,copy,io,contextlib
def vlines(ed):
    """[(page, line no), words] for every paragraph line; words with unreadable signs left out"""
    o=[]
    for i,l in enumerate(open(os.path.join(GD,"..",{"ZL":"data/raw/zl/ZL3b-n.txt","IT":"replication/IT2a-n.txt"}[ed]),encoding="latin-1")):
        m=re.match(r"<(f\w+)\.\d+\w*,(.)P\w>\s+(.*)",l)
        if not m: continue
        s=re.sub(r"<.*?>","",m[3].replace("<->",".")); s=re.sub(r"\[(.*?):.*?\]",r"\1",s); s=re.sub(r"@\d+;","*",s); s=re.sub(r"[{}']","",s); w=[odd.sq(y) for y in re.split(r"[.,\s]+",s.strip()) if re.fullmatch(r"[a-z]+",y)]
        if w: o.append(((m[1],i),w))
    return o
VL={e:vlines(e) for e in("ZL","IT")}
PG={"star":STAR,"bath":BATH}
def stretch(ed,nm): return [x for x in VL[ed] if x[0][0] in PG[nm]]
def pages(L):
    o=[]
    for (p,_),x in L:
        if not o or o[-1][0]!=p: o.append((p,[]))
        o[-1][1].extend(x)
    return o
def shufl(L,seed):
    r=random.Random(seed); return [(k,r.sample(x,len(x))) for k,x in L]
def seambk(L,seed): return [(k[1:],x) for k,x in book([(("x",)+k,x) for k,x in L],seed)]
def copyb(n):
    import families as F; o=[]
    for i in(1,2,3):
        W=F.mods().controls.words(f"data__controls__selfcitation__selfcite_seed{i}.txt"); o+=[lines(W[k:k+n],250) for k in range(0,len(W)-n+1,n)]
    return o
def pagemix(ed,n,seed):
    """whole pages drawn at random from the book, about n words, kept in book order"""
    P_=pages(VL[ed]); r=random.Random(seed); ix=list(range(len(P_))); r.shuffle(ix); t=0; k=[]
    for i in ix:
        if t>=n: break
        k.append(i); t+=len(P_[i][1])
    return cut([P_[i] for i in sorted(k)],n)
def split(s,top,k,seed=7):
    r=random.Random(seed); c=collections.Counter(w for _,x in s for w in x); t={w for w,_ in c.most_common(top)}; return [(i,[f"{w}_{r.randrange(k)}" if w in t else w for w in x]) for i,x in s]
SMALL={x:"p" for x in("per","pro","prae","pre","par","por","para","pora")}|{x:"q" for x in("quod","que","quae","qui","quam","quem","che","chi","qual")}
def abbr(s,seed=7):
    """half of the longer words cut to three letters; small words of the per/pro and que/quod kind written alike"""
    r=random.Random(seed); return [(i,[SMALL.get(w) or (w[:3]+"~" if len(w)>4 and r.random()<.5 else w) for w in x]) for i,x in s]
def scribe(name):
    import scribal as B
    f={n:f for n,_,f in B.M}[name]; s=B.join(f()); o=[]
    for i,(l,w) in enumerate(s):
        w=[q for q in norm(w.replace("ſ","s").replace("ʒ","z"))]
        if i%300==0: o.append((name+str(i),[]))
        o[-1][1].extend("".join(w).split() if w else [])
    return o
with contextlib.redirect_stdout(io.StringIO()): import scribal
DE=[n for n,_,_ in scribal.M if "German" in n and "Formulary" not in n]
def cached():
    f=os.path.join(OUTD,"st_texts.json")
    if os.path.exists(f): return json.load(open(f,encoding="utf8"))
    T={}
    for l in("latin","castilian","italianmed"): T.update(lang(l))
    T.update({"german_"+n.split()[0]:scribe(n) for n in DE}); T["french_412"]=scribe("Paris fr. 412, French"); T["dutch_herne"]=scribe("Brussels 3093-95, Dutch"); T["messy_vienna4135"]=scribe("Vienna 4135, Latin")
    T.update({"classic_pliny":pl(),"classic_celsus":P("celsus*.tess"),"classic_isidore":ISI(),"classic_columella":P("columella*.tess"),"classic_livy":P("exam/livy*.tess"),"classic_jerome":P("exam/jerome*.tess")})
    BL=["Latin","Italian","German","Spanish","English","Hungarian","Finnish","Turkish","Hebrew","Korean"]; T.update({"old_"+l:old(l) for l in BL}); T.update({"gospel_"+l:gospel(l,60000) for l in BL}); json.dump(T,open(f,"w",encoding="utf8")); return T
TX_=None
def tx():
    global TX_
    if TX_ is None: TX_=cached()
    return TX_
pre=lambda p:[k for k in tx() if k.startswith(p)]
def guidelist():
    g={"Latin medieval":pre("latin_"),"Latin all":pre("latin_")+pre("classic_"),"Latin star":[k for k in pre("latin_") if re.search("scot|torrella|bacon",k)],"Latin bath":[k for k in pre("latin_") if re.search("viterbo|trotula|platearius|aegidius",k)],"Castilian all":pre("castilian_"),"Castilian star":[k for k in pre("castilian_") if re.search("saber|picatrix|lapidario",k)],"Italian":pre("italianmed_"),"German medieval":pre("german_"),"French":["french_412"]}
    g.update({k[4:]+" Bible":[k] for k in pre("old_")}); return g
TONGUE=lambda k:"Latin" if k.startswith(("latin_","classic_","messy","gospel_Latin","Latin")) else "Castilian" if k.startswith(("castilian","gospel_Spanish","Castilian","Spanish")) else "Italian" if k.startswith(("italian","gospel_Italian","Italian")) else "German" if k.startswith(("german","gospel_German","German")) else "French" if k.startswith(("french","French")) else k.replace("gospel_","").split()[0]
GC={}
def guides(hidden=()):
    o={}
    for g,ks in guidelist().items():
        ks=tuple(k for k in ks if k not in hidden)
        if not ks: continue
        if ks not in GC: GC[ks]=S([tuple(x) for k in ks for x in tx()[k]],220)
        o[g]=GC[ks]
    return o
def prep(s):
    h,K=disguise(s,7); H=halves(h,500); return dict(h=h,K=K,T=[S(x,130) for x in H],pu=pairup(h,500))
def scores(p,G,R):
    a,b=[{w:G.names[j] for w,j in zip(T.names,r[0][1])} for T,r in zip(p["T"],R)]; W=[w for w in list(a)[:110] if w in b]; n=len(W); r=np.random.default_rng(0); f=lambda q:np.mean([a[W[x]]==b[W[q[x]]] for x in range(n)]); lk=np.mean([f(np.concatenate([r.permutation(np.arange(k,min(k+12,n))) for k in range(0,n,12)])) for _ in range(200)]); ag=[w for w in W if a[w]==b[w]]
    g=m=0
    for (T1,t,Y,u),q in zip(p["pu"],R): g+=quad(Y,G,q[0][1][u]); m+=sum(x.sum() for x in Y.C)
    return dict(halves=100*(f(range(n))-lk),agree=float(np.mean([agree(q,4)[:100].mean() for q in R])),unseen=1000*g/m,nag=len(ag),agright=sum(p["K"][w].split("_")[0]==a[w] for w in ag),pairs=[(w,a[w]) for w in ag])
def run(items,out,islands=6,n0=30,truth=True,meta=None,step=6):
    """items: (name, text, hidden books, guide names or None). Writes one line per text and guide."""
    done=set()
    if os.path.exists(out): done={(d["name"],d["guide"]) for d in map(json.loads,open(out,encoding="utf8"))}
    for z in range(0,len(items),step):
        jobs=[];tag=[]
        for nm,s,hid,gl in items[z:z+step]:
            GG={k:v for k,v in guides(hid).items() if (gl is None or k in gl) and (nm,k) not in done}
            if not GG: continue
            p=prep(s); own_=sum(own(t,Y) for _,t,Y,_ in p["pu"])/sum(sum(x.sum() for x in Y.C) for _,_,Y,_ in p["pu"])*1000; wh=S(p["h"],130)
            for g,G in GG.items():
                same=truth and hid and TONGUE(hid[0])==TONGUE(g); i=len(jobs); jobs+=[(p["T"][0],G,1),(p["T"][1],G,2),(wh,G,3)]; tag.append((nm,g,G,p,i,same,wh,own_,size(s)))
        if not jobs: continue
        R=solvemany(jobs,islands,n0); 
        with open(out,"a",encoding="utf8") as f:
            for nm,g,G,p,i,same,wh,o_,n in tag:
                d=dict(name=nm,guide=g,words=n,own=round(o_,1),same=bool(same),**scores(p,G,R[i:i+2]),wagree=float(agree(R[i+2],4)[:100].mean()),nsure=int((agree(R[i+2],4)[:100]>=.99).sum()),wfit=1000*quad(wh,G,R[i+2][0][1])/sum(x.sum() for x in wh.C))
                sure=[(p["K"][w],G.names[j]) for w,j,a in list(zip(wh.names,R[i+2][0][1],agree(R[i+2],4)))[:100] if a>=.99]; d["sure"]=sure
                if same:
                    d["sureright"]=sum(a.split("_")[0]==b for a,b in sure)
                    gs=set(G.names); q=[p["K"][w].split("_")[0]==G.names[j] for w,j in list(zip(wh.names,R[i+2][0][1]))[:100] if p["K"][w].split("_")[0] in gs]; d.update(right=int(sum(q)),of=len(q))
                d["pairs"]=[(p["K"][w],x) for w,x in d["pairs"]]; f.write(json.dumps(d,ensure_ascii=False,default=float)+"\n")
