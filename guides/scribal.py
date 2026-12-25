"""Manuscripts copied as written: how weakly can real scribes tie their words? Rules: WORD_TIES_PROTOCOL.md. python -X utf8 -B scribal.py > scribal.txt"""
from ties import *
import zipfile,tarfile,xml.etree.ElementTree as ET
SC="../data/raw/scribal/"
PUN=set(".,;:/¶|!?()«»\"“”·‧⸗[]{}<>⁘⁖⹎¿∙•†%⸫჻⁊"[:-1])|{"\u00b7","\u2016","\u2e35","\u0387","\ue5e2"}
def toks(line): return [w for w in "".join(" " if c in PUN else c for c in line.lower().replace("\u200d","").replace("⁊"," ⁊ ")).split() if not re.fullmatch(r"[\d*#=\-']+",w)]
def join(L):
    """L = list of lines (strings). A marked line-end split is joined and put on the first line."""
    o=[]; carry=False
    for l in L:
        l=l.replace("\xa0"," ").strip(); cut=bool(re.search(r"[-¬⸗=]$",l)); w=toks(re.sub(r"[-¬⸗=]$","",l)); 
        if carry and w and o and o[-1]: o[-1][-1]+=w[0]; w=w[1:]
        o.append(w); carry=cut
    return [(i,x) for i,w in enumerate(o) for x in w]
tag=lambda e:e.tag.split("}")[-1]
def page(b,few=5):
    r=ET.fromstring(b); out=[]
    for z in (e for e in r.iter() if tag(e) in("TextRegion","TextBlock")):
        ls=[]
        for l in (e for e in z if tag(e)=="TextLine"):
            if tag(z)=="TextBlock": t=" ".join(e.get("CONTENT","") for e in l.iter() if tag(e)=="String")
            else:
                te=[e for e in l if tag(e)=="TextEquiv"]; t="".join(x.text or "" for e in te[-1:] for x in e.iter() if tag(x)=="Unicode")
            if t.strip(): ls.append(t)
        if len(ls)>=few: out+=ls      # leaves out page numbers, running titles and short margin notes
    return out
def zipd(f,want): 
    Z=zipfile.ZipFile(SC+f); return [x for n in sorted(Z.namelist()) if n.endswith(".xml") and "__MACOSX" not in n and want(n) for x in page(Z.read(n))]
def cod2875():
    t=open(SC+"vienna2875/cod2875.xml",encoding="utf8").read(); t=t[t.index("<body"):]; t=re.sub(r"<expan>.*?</expan>","",t,flags=re.S); o=[]
    for a in re.findall(r"<ab\b.*?</ab>",t,re.S):
        l=[re.sub(r"\s+"," ",re.sub(r"<[^>]+>","",x)) for x in re.split(r"<lb\b[^>]*/>",a)[1:]]
        if len(l)>=5: o+=[x.replace("&amp;","&") for x in l]
    return o
REF=None
def ref(ids):
    global REF
    if REF is None:
        REF={}
        for d in glob.glob(SC+"ref_german/F*.xml"): REF[os.path.basename(d)[:-4]]=open(d,encoding="utf8").read()
    t=REF[ids]; tok=re.findall(r'<tok_dipl id="([^"]+)"[^>]*? utf="([^"]*)"',t); ix={a:i for i,(a,_) in enumerate(tok)}; o=[]
    for a,b in re.findall(r'<line id="[^"]+"[^>]*? range="([^".]+)(?:\.\.([^"]+))?"',t): i=ix[a]; j=ix[b or a]; o.append(" ".join(x for _,x in tok[i:j+1]).replace("&amp;","&").replace("&quot;",'"').replace("&apos;","'"))
    return o
def refhead(i): 
    ref(i); h=REF[i]; return {k:re.search(rf"^{k}: ?(.*)$",h,re.M)[1] for k in("text","medium","text-type","date","genre","library-shelfmark","extent-size","notes-transcription") if re.search(rf"^{k}: ?(.*)$",h,re.M)}
def files(d,want): return [x for f in sorted(glob.glob(SC+d+"/*.xml")) if want(f) for x in page(open(f,"rb").read())]
M=[("Salamanca 2709, Castilian","A strict",lambda:files("salamanca2709",lambda f:"normalized" in f)),
   ("Paris fr. 412, French","A strict",lambda:files("bnf_fr412",lambda f:1)),
   ("Brussels 3093-95, Dutch","A signs",lambda:zipd("herne_kbr3093/kbr3093.zip",lambda n:1)),
   ("Vienna 4135, Latin","A signs",lambda:zipd("vienna4135/cod4135.zip",lambda n:"/page/" in n and "sample" not in n)),
   ("Vienna 2875, German","A signs",cod2875),
   ("Klosterneuburg 48, German","A signs",lambda:zipd("klosterneuburg48/cod48.zip",lambda n:"/page/" in n)),
   ("Formulary 463, German","apart",lambda:zipd("frederick463/a.zip",lambda n:1))]
REFS=[("F116","astrological medicine","A strict"),("F120","surgery","A strict"),("F167","herbal, recipes","apart"),("F001","natural history","apart"),("F137","magic","A strict"),("F015","household recipes","apart"),("F112","lives of the Fathers","A strict"),("F065","book of wisdom","A strict"),("F089","Passion tract","apart"),("F241","chronicle","A strict"),("F218","Lancelot in prose","A strict")]
M+=[(f"{i} {s}, German",t,(lambda i=i:ref(i))) for i,s,t in REFS]

VS={(e,h):sum((V(e,x) for x in h),[]) for e in("ZL","IT") for h in("23","1")}
def vat(n,h):
    v=[]
    for e in("ZL","IT"):
        s=VS[e,h]
        if len(s)>=n-200: v+=[tie(x) for x in stretches(s,min(n,len(s)))]
    return np.mean(v) if v else float("nan")
def score(only=None):
    print("tie = thousandths of a bit a word saved by the word before, inside lines, unseen half; V = Voynich scribes 2 and 3 at the same length")
    for n,t,f in M:
        if only and only not in n: continue
        try: s=join(f())
        except Exception as e: print(n,"not read:",repr(e)); continue
        if len(s)<8000: print(n,"too short or missing",len(s)); continue
        k=min(N,len(s)); q=stretches(s,k); a=[tie(x) for x in q]; v=vat(k,"23"); v1=vat(k,"1") if k<=10400 else float("nan"); kinds=len({w for _,w in q[0]})
        print(f"{n:36s} {t:9s} {len(s):6d} words | {len(q)} x {k} | tie {np.mean(a):7.1f} (low {min(a):6.1f}) = {np.mean(a)/v:5.1f} V (V {v:5.1f}) | shuffled {np.mean([tie(x,shuf=1) for x in q]):5.1f} | run together {np.mean([tie(flat(x)) for x in q]):7.1f} | kinds of word {kinds}",flush=True)
    # short pieces, also at the size where scribe 1 can be compared
    print("at 10,300 words: Voynich scribes 2+3 %.1f, scribe 1 %.1f"%(vat(10300,"23"),vat(10300,"1")))
    for n,t,f in M:
        if only and only not in n: continue
        try: s=join(f())
        except Exception: continue
        if len(s)>=10300: a=[tie(x) for x in stretches(s,10300,4)]; print(f"{n:36s} {np.mean(a):7.1f} (low {min(a):6.1f})",flush=True)
if __name__=="__main__": score(sys.argv[1] if len(sys.argv)>1 else None)
