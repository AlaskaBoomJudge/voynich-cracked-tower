"""(b) does the line maker behave as its author reports, and do our adapters feed it what the author's loader would?"""
from fair import *; import loader as LO
ZL=ROOT3/"data/raw/zl/ZL3b-n.txt"; LM_=RV.LM
EXPLORE="f1 f2 f3 f4 f9 f10 f11 f14 f15 f23 f24 f25 f29 f33 f35 f37 f39 f41 f53 f57 f58 f66 f68 f71 f75 f79 f82 f85-86 f89 f93 f94 f95 f96 f101 f106 f108 f111 f112".split()
CHECK="f5 f7 f13 f16 f17 f20 f21 f22 f26 f27 f28 f30 f34 f38 f40 f43 f52 f54 f55 f56 f65 f67 f70 f73 f76 f77 f78 f81 f84 f87 f88 f90 f100 f103 f104 f107 f113 f115".split()
def allpages():
    P=[p for p in LO.parse(ZL.read_text(encoding="latin-1")) if p.name!="f116v"]
    for p in P: p.lines=[l for l in p.lines if l.kind!="Lx"]
    return P
def side(P,leaves,lang): return [p for p in P if p.leaf in leaves and p.language==lang and any(l.kind[0]=="P" and l.words for l in p.lines)]
def nums(t,seed): x=RV.ME.from_words(t,LO.glyphs); o=RV.ME.measure_all(x,n=30,seed=seed); W=[w for p in t for l in p for w in l]; o["length"]=float(np.mean([len(LO.glyphs(w)) for w in W])); return o
def oj(a): t,s=a; return nums(t,s)
if __name__=="__main__":
    P=allpages(); X=side(P,EXPLORE,"B"); C=side(P,CHECK,"B"); q=lambda t:RV.V["quick_text"](t); rd=lambda d:{k:round(float(v),4) for k,v in d.items()}
    print("style B pages: first half",len(X),"words",sum(len(l.words) for p in X for l in p.lines if l.kind[0]=="P"),"| second half",len(C),"words",sum(len(l.words) for p in C for l in p.lines if l.kind[0]=="P"))
    print("fit target, ours  ",rd(q(RV.ME.from_manuscript(X,LO.glyphs)))); print("fit target, author",rd(json.load(open(LM_/"results/line2_fit_B.json"))["target"]))
    S=json.load(open(LM_/"results/line2_fit_B.json"))["best"]["setting"]; L=RV.line_make2.learn(X); sh=[[(s,len(ws)) for s,ws in pg] for pg in RV.line_make.page_rows(C)]
    made=[RV.line_make2.make(S,L,sh,seed=95000+s) for s in range(5)]
    # the same pages through our text files and our reader
    import tempfile
    p=A/"_tmp_g.txt"; o=["# t"]; # rare signs: put the braces back as in our files
    G2=re.compile(r"[\uE000-\uF8FF]")
    for pg in X:
        o.append("@sheet x"); o.append("@page "+pg.name); o+=[("P " if l.starts_paragraph else "L ")+" ".join(G2.sub(lambda m:"@%d;"%(ord(m.group())-0xE000),w) for w in l.words) for l in pg.lines if l.kind[0]=="P" and l.words]
    p.write_text("\n".join(o)+"\n",encoding="utf8"); X2=RV.read(p); p.unlink(); L2=RV.line_make2.learn(X2); m2=[RV.line_make2.make(S,L2,sh,seed=95000+s) for s in range(5)]; print("same words through our reader (rare signs renamed back):",[[[ [RV.dec(w) for w in l] for l in y] for y in t]==[[[G2.sub(lambda m:"@%d;"%(ord(m.group())-0xE000),w) for w in l] for l in y] for y in u] for t,u in zip(m2,made)])
    with PPE4() as pool: N=list(pool.map(oj,[(t,s) for s,t in enumerate(made)]))
    pub={"M1":(2.185,2.2136),"M2":(-.0052,-.0005),"M3":(.2438,.2765),"M4":(-.2125,-.0461),"M5":(.7226,.7344),"M6":(.1018,.1511),"M7":(.0041,.0119),"M8":(.685,.7036),"M9":(-.038,.0152),"M10":(.0401,.0473),"length":(4.6573,4.694)}
    print("second half, version 2, five texts: low to high, ours | author's file")
    for k,(a,b) in pub.items(): v=[n[k] for n in N]; print(f"{k:7s}{min(v):8.4f}{max(v):8.4f} |{a:8.4f}{b:8.4f}")
    # what our learning files hold against the author's loader, page by page
    D={p.name:p for p in P}
    for m in ROUNDS:
        c=Counter(); br=Counter()
        for y in RV.read(B/f"give/{m}.learn.txt"):
            a=[l for l in D[y.name].lines if l.kind[0]=="P" and l.words]; c["our lines"]+=len(y.lines); c["his lines"]+=len(a); c["gaps at drawings"]+=sum(l.gaps.count("-") for l in a); c["uncertain spaces"]+=sum(l.gaps.count(",") for l in a)
            c["our words"]+=sum(len(l.words) for l in y.lines); c["his words"]+=sum(len(l.words) for l in a)
            if len(a)!=len(y.lines): br[y.name]+=1; continue
            for u,v in zip(y.lines,a):
                c["start flag differs"]+=u.starts_paragraph!=v.starts_paragraph; w=[re.sub(r"[{}]","",RV.dec(z)) for z in u.words]; w=[re.sub(r"@(\d+);",lambda k:chr(0xE000+int(k[1])),z) for z in w]; c["line differs"]+=w!=v.words; c["words with a joined sign in braces"]+=sum("{" in RV.dec(z) for z in u.words)
        print(m,dict(c),"pages with other line counts",dict(br))
        pg=RV.read(B/f"give/{m}.learn.txt"); hp=[D[y.name] for y in pg]; a=q(RV.ME.from_words([[l.words for l in y.lines] for y in pg],LO.glyphs)); b=q(RV.ME.from_manuscript(hp,LO.glyphs)); print("   fit target ours",rd(a),"his loader, gaps kept",rd(b),"| difference in his loss units %.3f"%RV.V["loss"](a,b,"wide"))
        # noise of his loss at this size: same setting, other seeds
        F=json.load(open(R3/"fits.json"))[f"{m}.2"]; L=RV.line_make2.learn(pg); ls=[RV.V["loss"](q(RV.ME.from_words(RV.line_make2.make(F["setting"],L,L["shape"],seed=300+s),LO.glyphs)),a,"wide") for s in range(20)]; pl=[RV.V["loss"](q(RV.ME.from_words(RV.line_make2.make(S,L,L["shape"],seed=300+s),LO.glyphs)),a,"wide") for s in range(20)]; print("   refit: reported loss %.2f, same setting with 20 new seeds %.2f (spread %.2f); published setting %.2f (%.2f)"%(F["loss"],np.mean(ls),np.std(ls),np.mean(pl),np.std(pl)))
