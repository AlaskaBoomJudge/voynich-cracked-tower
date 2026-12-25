import sys; sys.argv=["x","none"]; exec(open(__file__.replace("details","clock"),encoding="utf8").read().split('if __name__=="__main__"')[0])
for src,c in(("ZL",True),("ZL",False),("IT",True)):
    D=coll(src,c); x=D["words/par","starred"]; n=np.bincount(x,minlength=60); print(src,c,"starred paragraphs",len(x),"words 22..36:",n[22:37].tolist())
    o=defaultdict(int)
    for p in V.load(src,c):
        if p["I"]=="S":
            for q in V.paragraphs(p):
                if sum(len(w) for w,_ in q)==28: o[p["name"]]+=1
    print("   28s by page",dict(o)); print("   ring words",sorted(D["words/ring","all"].tolist()))
def steady(X):
    """spread of the word count and of the width, line by line, within pages (share of page mean)"""
    a=[];b=[]
    for q in X.p:
        if len(q)<4: continue
        n=np.array([len(l) for l in q],float); w=np.array([l.sum() for l in q]); a+=list(n/n.mean()-1); b+=list(w/w.mean()-1)
    f=lambda v:np.subtract(*np.percentile(v,[75,25]))/1.349
    return len(a),f(a),f(b)
print("steadiness: spread of words per line, spread of width in signs, ratio")
for src in("ZL","IT"):
    D=coll(src)
    for s in("scribe1","scribe2","scribe3"): n,a,b=steady(D["words/line",s]); print(f"{src} {s} {n} {a:.3f} {b:.3f} {a/b:.2f}")
for f in sorted(glob.glob(R+"recut/texts3/*.txt")):
    if any(k in f for k in("seam","voyn","latin")): continue
    n,a,b=steady(bookpages([l.split() for l in open(f,encoding="utf8")])); print(f"{os.path.basename(f)} {n} {a:.3f} {b:.3f} {a/b:.2f}")
