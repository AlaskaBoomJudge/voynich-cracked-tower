"""Ready to fight? Dummy words, repeatability, format, sign loss, and how much is copied from the learning sheets. Judged sheets are not used."""
import kit; from syllable import *; import syllable as SY, gen_e_side as GE, ring, tempfile, os
def dummy(r):
    rng=random.Random(5); s=(B/f"give/{r}.layout.txt").read_text(encoding="utf8"); o=[]
    for l in s.splitlines(): o.append(l[:2]+" ".join(rng.choice(["qokeedy","daiin","@152;","zzz"]) for _ in l[2:].split()) if l[:2] in ("P ","L ") else l)
    p=os.path.join(tempfile.gettempdir(),f"dummy_{os.getpid()}.txt"); Path(p).write_text("\n".join(o)+"\n",encoding="utf8"); return p
def look(name,r,f,mod,kind,short):
    s=f.read_text(encoding="utf8"); T=kit.parse(s); lay=kit.parse((B/f"give/{r}.layout.txt").read_text(encoding="utf8"))[0]; sh=lambda t:[(b["key"],p["name"],ps,len(l)) for b in t for p in b["pages"] for ps,l in p["lines"]]
    body="\n".join(l for l in s.splitlines() if l[0]!="#")+"\n"; d=dummy(r); a=mod.texts(kind,r,range(9000,9002))[0]; b=mod.texts(kind,r,range(9000,9002),d)[0]; os.remove(d)
    L=(B/f"give/{r}.learn.txt").read_text(encoding="utf8"); L=GE.short_text(L) if short else L; learn=kit.parse(L)[0]
    c=[ring.copied(t,learn) for t in T[:3]]; c=[sum(x)/3 for x in zip(*c)]; W=[["".join(w) for l in kit.T.lines_of(t) for w in l] for t in (T[0],learn)]
    print(f"{name:24s} {r} texts {len(T)} | shape right {all(sh(t)==sh(lay) for t in T)} | file survives the kit {kit.dump(T)==body} | same with dummy words {a==b} | same again {body.startswith(a)} | all texts differ {len({str(t) for t in T})==len(T)} | known words {c[0]:.0f}%, copied runs {c[1]:.1f}%, longest {c[2]:.0f}; one sign of slack {c[3]:.1f}%, longest {c[4]:.0f} | mean length {sum(map(len,W[0]))/len(W[0]):.2f}, learning {sum(map(len,W[1]))/len(W[1]):.2f}",flush=True)
if __name__=="__main__":
    code=Code()
    for r in ("A1","A2","B1","B2"):
        ws=[w for k,x in read(B/f"give/{r}.learn.txt") if x for w in x]; print(r,"learning words, coded and back:",all(code.dec(code.enc(w))==w for w in ws),"| learning file survives the kit:",kit.dump(kit.parse((B/f"give/{r}.learn.txt").read_text(encoding="utf8")))==(B/f"give/{r}.learn.txt").read_text(encoding="utf8").split("\n",1)[1], "| short(short)=short:",all(GE.short(GE.short(w))==GE.short(w) for w in ws))
    for r in ("A1","A2","B1","B2"):
        for k in ("frozen","refit"): look(SY.NAME[k],r,OUT/f"{SY.NAME[k]}.{r}.txt",SY,k,False)
    for r in ("B1","B2"):
        for k in ("best","refit"): look(GE.NAME[k],r,GE.SIDE/f"{GE.NAME[k]}.{r}.txt",GE,k,True)
