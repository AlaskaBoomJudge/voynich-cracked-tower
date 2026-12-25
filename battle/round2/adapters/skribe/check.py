"""Text files -> battle reader and back: nothing lost, layout kept, 40 different texts; reprint counts against the LEARNING sheets only. No judged word is used."""
import sys; from pathlib import Path
from kit import *; import ring
D=Path(__file__).resolve().parents[2]/"texts"
if __name__=="__main__":
  for r in ROUNDS:
    learn=parse((B/f"give/{r}.learn.txt").read_text(encoding="utf8"))[0]; lay=parse((B/f"give/{r}.layout.txt").read_text(encoding="utf8"))[0]
    sh=lambda t:[(b["key"],p["name"],ps,len(l)) for b in t for p in b["pages"] for ps,l in p["lines"]]; W=[w for w in T.words_of(learn)]
    print(r,"learning sheets: word length %.2f, kinds of words per 1000 %.0f"%(np.mean([len(w) for w in W]),1000*len(set(W[:3500]))/3500))
    for v in ("as_published","refitted","slots_off"):
        s=(D/f"skribe_{v}.{r}.txt").read_text(encoding="utf8"); t=parse(s); assert len(t)==40 and all(sh(x)==sh(lay) for x in t)
        assert [x[2:].split() for x in s.splitlines() if x[:2] in("P ","L ")]==[["".join(w) for w in l] for x in t for l in T.lines_of(x)]; assert len({dump([x]) for x in t})==40
        w=T.words_of(t[0]); c=copied(t[0],learn) if 0 else ring.copied(t[0],learn); print("  %-13s round trip ok | length %.2f, kinds per 1000 %.0f | known words %.0f%%, copied runs %.1f%% (longest %d), with one sign of slack %.1f%%"%(v,np.mean([len(x) for x in w]),1000*len(set(w[:3500]))/3500,*c[:4]))
