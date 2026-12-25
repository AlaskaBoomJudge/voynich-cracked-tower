"""Checks of the E3 adapter. a: his published numbers come back from his own code; b: speed cache changes nothing; c: signs; d: dummy words; e: word-count lines against his own lines, on LEARNING sheets"""
import os,sys,random,tempfile,shutil,re; from pathlib import Path
from e3_adapter import *
import e3_adapter as EA
import mechanism.corpus as C
def his(half):
    real=C.parse; C.parse=lambda p,**k:real(p,**k) if p==C.ZL else []      # his second reading (IT2a) is not on disk; only his real-text error count needs it
    E2.load_voynich=C.load_voynich; h=E3.halves()[half]; C.parse=real; return h
if __name__=="__main__":
    w=sys.argv[1]
    if w=="a":
        d=tempfile.mkdtemp(); os.makedirs(d+"/data"); shutil.copy(B.parent/"data/raw/zl/ZL3b-n.txt",d+"/data/"); os.chdir(d)
        for half,run in (("even","primary:HGR2"),("odd","secondary:HGR2")):
            h=his(half); p=PF[run]["params"]; print(half,"tokens",h.ntok(),"pages",len(h.pages)); g=E3.HGR2(h,m=p["m"]).generate(h,p,seed=0); t=E3.targets(g,False); v=E3.targets(h,False)
            f=Fast(h,m=p["m"]).generate(h,p,seed=0); print(" cache gives same text:",[l.toks for x in g.pages for l in x.lines]==[l.toks for x in f.pages for l in x.lines])
            for k in t: print("  %-9s ours %.6f  published %.6f | real text ours %.5f published %.5f"%(k,t[k],PF[run]["fit_values"][k],v[k],PF["training_targets"][half][k]))
    if w=="c":
        for r in HALF:
            s=(B/f"give/{r}.learn.txt").read_text(encoding="utf8"); c=read(B/f"give/{r}.learn.txt",r); body=[x for x in s.splitlines() if x[0] not in "#"]; print(r,"round trip identical:",text(c,0)==body,"| rare signs",len(ENC),"| other characters",sorted(set("".join(dec(w) if 0 else w for p in c.pages for l in p.lines for w in l.toks))-set("abcdefghijklmnopqrstuvwxyz")-set(DEC)))
    if w=="d":
        for r in ("A1","B2"):
            s=(B/f"give/{r}.layout.txt").read_text(encoding="utf8"); g=random.Random(1); o="\n".join(x[:2]+" ".join("".join(g.choice("abcdehiklnoqrsty") for _ in range(g.randint(1,9))) for _ in x[2:].split()) if x[:2] in ("P ","L ") else x for x in s.splitlines()); f=Path(tempfile.mkdtemp())/f"{r}.layout.txt"; f.write_text(o,encoding="utf8")
            for v in sys.argv[2:]: print(r,v,"dummy words change nothing:",one((r,v,3,f))[0]==one((r,v,3,None))[0])
    if w=="e":
        for r in HALF:
            init(r); TR=EA.TR; vt=targets(TR); prm=params(r,sys.argv[2]); g=Fast(TR,m=prm["m"]); g.learn_lengths(TR); N=6; a=[g.generate(TR,prm,seed=s) for s in range(N)]; b=[g.write(TR,prm,s) for s in range(N)]; ln=lambda c:[len(" ".join(l.toks)) for p in c.pages for l in p.lines]
            A,Z=mean([targets(x) for x in a]),mean([targets(x) for x in b]); print(r,"%-10s %9s %9s %9s"%("","learning","his lines","our lines")); [print("   %-10s"%k," ".join("%9.4f"%(x[k] if x[k] is not None else float("nan")) for x in (vt,A,Z))) for k in vt]
            print("   words     %9d %9.0f %9.0f"%(TR.ntok(),np.mean([x.ntok() for x in a]),np.mean([x.ntok() for x in b]))); ws=lambda q:np.mean([len(eva_units(w)) for x in q for p in x.pages for l in p.lines for w in l.toks]); print("   signs/word  %7.3f %9.3f %9.3f"%(ws([TR]),ws(a),ws(b))); print("   letters/line, spread:",*["%.1f %.1f"%(np.mean(x),np.std(x)) for x in (ln(TR),sum(map(ln,a),[]),sum(map(ln,b),[]))],flush=True)
