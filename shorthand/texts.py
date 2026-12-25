"""Texts: Voynich by scribe and reading, books, real manuscripts, fakes. A text = list of lines (words, top, end)."""
import re,sys,unicodedata,random,zipfile
from collections import Counter,defaultdict
sys.path[:0]=["shorthand","pixels","edges/fit"]
from facts import inf
N=5000
def joinM(w): return w.replace("cth","T").replace("ckh","K").replace("cph","P").replace("cfh","F").replace("ch","C").replace("sh","S")
def group(w): # third alphabet
    w=joinM(w); w=re.sub(r"i+[nrlm]?",lambda m:{"n":"N","r":"R","l":"L","m":"M"}.get(m[0][-1],"I") if len(m[0].rstrip("nrlm"))==1 else {"n":"V","r":"W","l":"X","m":"Y"}.get(m[0][-1],"J"),w); w=re.sub(r"e{2,}","E",w); w=w.replace("qo","Q"); return w.replace("ol","1").replace("or","2").replace("al","3").replace("ar","4")
ALPH={"main":joinM,"eva":lambda w:w,"group":group}
_c={}
def voy(tr):
    """page, scribe, style, lines"""
    if tr in _c: return _c[tr]
    raw=open("data/raw/zl/ZL3b-n.txt",encoding="utf8",errors="replace").read(); meta={m[1]:dict(re.findall(r"\$(\w)=(\w)",m[2])) for m in re.finditer(r"(?m)^<(f[^.>,\s]+)>\s*<!([^>]*)>",raw)}
    if tr=="IT": raw=open("replication/IT2a-n.txt",encoding="utf8",errors="replace").read()
    P=[];cur=None
    for l in raw.split("\n"):
        m=re.match(r"<(f[^.>,\s]+)>",l)
        if m: cur=(m[1],[]); P.append(cur); continue
        m=re.match(r"<f[^>]*?,[@+*=&~/!]*(P\w*)[^>]*>\s*(.*)",l)
        if not m or cur is None: continue
        t=m[2]; top="<%>" in t; end="<$>" in t; t=re.sub(r"<->",".",t); t=re.sub(r"<[^>]*>","",t); t=re.sub(r"\[([^:\]]*):[^\]]*\]",r"\1",t); t=re.sub(r"@\d+;","?",t); t=re.sub(r"[{}'!]","",t); q=[x for x in re.split(r"[.,\s]+",t) if x]
        if q: cur[1].append((q,top,end))
    _c[tr]=[(n,meta.get(n,{}).get("H","?"),meta.get(n,{}).get("L","?"),L) for n,L in P]; return _c[tr]
def cut(L,n=N,back=False):
    """first or last n words"""
    o=[];c=0
    for l in (reversed(L) if back else L):
        w=list(l[0]); k=n-c
        if k<=0: break
        if len(w)>k: w=w[-k:] if back else w[:k]
        o.append((w,l[1],l[2])); c+=len(w)
    assert c==n,c; return o[::-1] if back else o
STY={"1":"A","2":"B","3":"B"}
def vlines(tr,h,a="main"): f=ALPH[a]; return [([f(w) for w in l[0]],l[1],l[2]) for n,H,S,L in voy(tr) if H==h and S==STY[h] for l in L]
def vsample(tr,h,a="main"): L=vlines(tr,h,a); return [cut(L),cut(L,back=True)]
SK=None
def pour(words):
    """5,000 words into scribe 3's lines"""
    global SK
    if SK is None: SK=cut(vlines("ZL","3"))
    o=[];i=0
    for w,t,e in SK: o.append((words[i:i+len(w)],t,e)); i+=len(w)
    return o
def norm(t):
    t=re.sub(r"[-¬]\s*\n\s*","",t.lower().replace("&"," et ").replace("æ","e").replace("œ","e").replace("ç","z").replace("ñ","nn")); t="".join(c for c in unicodedata.normalize("NFD",t) if not unicodedata.combining(c))
    return [w.replace("ae","e").replace("oe","e").replace("j","i").replace("v","u") for w in re.findall(r"[a-z]+",t)]
MB="data/raw/medieval_books/"
BK={"Egerton":"latin_herbarium_egerton747","Platearius":"latin_platearius_practica","Scot":"latin_michael_scot_liber_introductorius","Colours":"italianmed_libro_dei_colori_sec15","Bacon":"latin_bacon_secretum_secretorum","Macer":"latin_macer_floridus","Lapidary":"castilian_lapidario_alfonso_x"}
CHOOSE=["Egerton","Platearius","Scot","Colours"]; KEEP=["Bacon","Macer","Lapidary"]
def book(b):
    if b not in _c: _c[b]=norm(open(MB+BK[b]+".txt",encoding="utf8",errors="ignore").read())
    return _c[b]
def spots(W,n=N): a=min(1000,max(0,len(W)-2*n)//3); b=max(a+n,int(len(W)*.55)); b=min(b,len(W)-n); assert b>=a+n,len(W); return [W[a:a+n],W[b:b+n]]
# ---- real manuscripts, own lines
PUN=set(".,;:/¶|!?()«»\"“”·‧⸗[]{}<>•†%⸫⟦⟧∕‐*#÷'\u2e35")
def scribal(name,marks="with"):
    """marks: 'with' letter+mark one sign; 'apart' mark is its own sign; 'none' marks removed (special letters stay)"""
    import importlib.util; sp=importlib.util.spec_from_file_location("realms","edges/fit/real.py"); real=importlib.util.module_from_spec(sp); sp.loader.exec_module(real)
    k=("sc",name)
    if k not in _c: _c[k]=real.raw(name)
    o=[]; code={}
    for p,B in _c[k]:
        for L in B:
            if len(L)<5: continue
            carry=False
            for l in L:
                t=unicodedata.normalize("NFD",l[3].lower().replace("\xa0"," ").replace("ꝙ;","ꝙ").replace("q;","ꝗ").replace("b;","b\u0363"))
                if name=="vienna4135": t=t.replace(" ̃","̃").replace(" ̾","̾")
                t="".join(" " if c in PUN else c for c in t if c!="\u200d"); w=[]
                for x in re.sub(r"[-¬=]\s*$","",t).split():
                    if re.fullmatch(r"[\d]+",x): continue
                    u=[]
                    for c in x:
                        if unicodedata.combining(c):
                            if marks=="none": continue
                            if marks=="with" and u: u[-1]+=c; continue
                        u.append(c)
                    if u: w.append("".join(code.setdefault(z,chr(0x5000+len(code))) if len(z)>1 else z for z in u))
                if w: o.append((w,False,False))
    return o
SCR={"Vienna 4135 (Latin, real marks)":("vienna4135","with"),"  same, mark = own sign":("vienna4135","apart"),"  same, marks removed":("vienna4135","none"),"Salamanca 2709 (Castilian)":("salamanca","with"),"Paris fr. 412 (French)":("paris412","with"),"Brussels 3093 (Dutch)":("herne3093","with"),"Formulary 463 (German)":("frederick","with"),"Klosterneuburg 48 (German)":("kloster48","with"),"Vienna 2875 (German)":("vienna2875","with")}
def scr(k): L=scribal(*SCR[k]); return [cut(L),cut(L,back=True)]
def filelines(f): return [([joinM(w) for w in re.split(r"[.\s]+",l) if w],False,False) for l in open(f,encoding="utf8") if l.strip()]
RT="data/raw/rt2026/data__controls__"
# ---- fakes learned from a sample
def chain(L,k,seed):
    P=[("p","x","x",[l[0] for l in L])]; o=inf.f_chain(P,seed,k)[0][3]; return [(w,l[1],l[2]) for w,l in zip(o,L)]
def pages(L): # neighbourhoods as pages, for the fakes that use page habits
    o=[];cur=[];c=0
    for l in L:
        cur.append(l[0]); c+=len(l[0])
        if c>=250: o.append(("b%d"%len(o),"x","x",cur)); cur=[];c=0
    if cur: o.append(("b%d"%len(o),"x","x",cur))
    return o
def partfake(L,seed,copy=False):
    o=(inf.f_copy if copy else inf.f_parts)(pages(L),seed); q=[l for p in o for l in p[3]]; return [(w,l[1],l[2]) for w,l in zip(q,L)]
