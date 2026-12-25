"""Sets up one work folder per match for quimqu's skribe (Quim Quadrada, MIT). His files are copied, byte for byte, never edited.
Added around them: (1) an empty stand-in for pandas (only his loader of the whole book needs pandas; we use his own SCRIBE_CORPUS door instead),
(2) night_generator/slots.json, which was not among the downloaded files (see SLOTS), (3) corpus.json made from the learning sheets only."""
import sys,re,json,shutil
from pathlib import Path
HERE=Path(__file__).resolve().parent; ROOT=HERE.parents[3]; SRC=ROOT/"data/raw/rivals/skribe"
# Stand-in for the missing slots.json: the published 12-slot word template of Zattera (2022), which has the same shape as his slot_ok() expects
# (runs of e and i are one piece, bench gallows are one piece). NOT his file.
SLOTS=["q s d","o y","l r","t k p f","ch sh","cth ckh cph cfh","e ee eee","s d","o a","i ii iii","d l r m n","y"]
OK=set('abcdefghiklmnopqrstyj') # his alphabet; words with other signs are dropped, as in his load_real()
META={"A":dict(lang="A",hand="1",section="herbal"),"B":dict(lang="B",hand="3",section="stars")}
def read(path,meta,words=True):
    """battle text file -> his list of lines. words=False: layout, words are kept as they come and nothing is dropped"""
    L=[];sheet=page=None
    for r in Path(path).read_text(encoding="utf8").splitlines():
        k,_,v=r.partition(" ")
        if k=="@sheet": sheet=v
        elif k=="@page": page=v
        elif k in ("P","L"):
            w=v.replace("."," ").split()
            if words: w=[re.sub(r'\{([^}]*)\}',r'\1',x) for x in w]; w=[x for x in w if x and all(c in OK for c in x)]
            if w: L.append(dict(page=page,quire=sheet[0],locus="",sheet=sheet,**meta,ps=int(k=="P"),pe=0,ws=w,gb=[False]*len(w)))
            elif k=="P": print("  a paragraph's first line had no readable word",page)
    for i,l in enumerate(L): l["pe"]=int(i==len(L)-1 or L[i+1]["ps"]==1 or L[i+1]["page"]!=l["page"])
    return L
def setup(d,corpus):
    d=Path(d); (d/"scribe").mkdir(parents=True,exist_ok=True); (d/"night_generator").mkdir(exist_ok=True)
    for f in ("scribe.py","measures.py","calibrate_length.py","calibrate_families.py"): shutil.copyfile(SRC/"scribe"/f,d/"scribe"/f)
    shutil.copyfile(SRC/"LICENSE",d/"LICENSE")
    (d/"night_generator/slots.json").write_text(json.dumps([s.split() for s in SLOTS])); (d/"scribe/pandas.py").write_text("# empty stand-in, never used: the text comes in through SCRIBE_CORPUS\n")
    (d/"corpus.json").write_text(json.dumps(corpus),encoding="utf8")
if __name__=="__main__":
    for m in ("A1","A2","B1","B2"):
        p=ROOT/f"battle/give/{m}.learn.txt"; L=read(p,META[m[0]]); a=sum(len(r[2:].split()) for r in p.read_text(encoding="utf8").splitlines() if r[:2] in("P ","L ")); n=sum(len(l["ws"]) for l in L)
        setup(HERE/f"work_{m}",L); print(m,"lines",len(L),"words",n,"of",a)
