"""Were the outside programs crippled by the battle's layout rule? The same programs run the way their authors run them.
native_run.py e3 A1 refitted|published N  : Beyer's own generate(), given the LETTER COUNT of each real judged line (his design; a gift the battle does not allow)
native_run.py syll A1 refit|frozen N      : SachekDenis's own document(), with his own lines and paragraphs, laid on the judged pages by word count
Texts -> w/new/texts/<e3|syll>_native_<version>.<round>.txt"""
import sys; from pathlib import Path
sys.dont_write_bytecode=True; H=Path(__file__).resolve().parent; AD=H.parent/"adapters"; W=H/"w/new"; SWAP=dict(A1="A2",A2="A1",B1="B2",B2="B1")
k,r,v,n=sys.argv[1],sys.argv[2],sys.argv[3],int(sys.argv[4]); J=W/f"give/{SWAP[r]}.learn.txt"; o=[]
if k=="e3":
    sys.path.insert(0,str(AD)); import e3_adapter as E; E.B=W; E.init(r); prm=E.params(r,v); g=E.E3.HGR2(E.TR,m=prm["m"]); L=E.read(J,r); nw=[]
    for i in range(n):
        c=g.generate(L,prm,seed=300+i)
        for p,q in zip(c.pages,L.pages):
            p.sheet=q.sheet
            for a,b in zip(p.lines,q.lines): a.start=b.start
        nw.append(c.ntok()); o+=E.text(c,i)
    print(k,r,v,"words",sum(nw)/n,"real",L.ntok())
else:
    sys.path.insert(0,str(AD/"syllable_gen_e")); import syllable as Y; from files import *
    code=Code(); doc=paragraphs(read(W/f"give/{r}.learn.txt",code)); cfg=Y.config(v,r); g=Y.build(doc,cfg); lay=read(J); pages=[]; sheet=None
    for t,ws in lay:
        if t.startswith("@sheet"): sheet=t
        elif t.startswith("@page"): pages.append([sheet,t,0])
        elif ws: pages[-1][2]+=len(ws)
    tot=sum(p[2] for p in pages)
    for i in range(n):
        D=Y.ST.generate_matched(g,cfg,300+i,tot); o.append(f"@text {i}"); it=iter([(j==0,l) for p in D for j,l in enumerate(p)]); done=0; goal=0; ls=None
        for a,(s,p,c) in enumerate(pages):
            if s!=ls: o.append(s); ls=s
            o.append(p); goal+=c; first=True
            while done<goal or a==len(pages)-1:
                x=next(it,None)
                if x is None: break
                o.append(("P " if x[0] or first else "L ")+" ".join(code.dec(w) for w in x[1])); done+=len(x[1]); first=False
    print(k,r,v,"words",done,"real",tot)
(W/f"texts/{k}_native_{v}.{r}.txt").write_text("\n".join(o)+"\n",encoding="utf8")
