import glob,os; from core import *
def books(P):
    T=sum(len(l[0]) for _,x in P for l in x)
    for f in sorted(glob.glob("data/raw/medieval_books/*.txt")):
        w=re.findall(r"[^\W\d_]+",open(f,encoding="utf8",errors="replace").read().lower())
        if len(w)>=T and "SOURCE" not in f: yield os.path.basename(f)[:-4],pour(P,w[:T])
