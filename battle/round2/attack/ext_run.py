"""ext_run.py W ROUND KIND BASE N : e3_refitted | e3_published | syll, in a process of its own (module names clash otherwise). Imports the adapters unedited."""
import sys; from pathlib import Path
sys.dont_write_bytecode=True
W,r,k,base,n=Path(sys.argv[1]),sys.argv[2],sys.argv[3],int(sys.argv[4]),int(sys.argv[5]); AD=Path(__file__).resolve().parents[1]/"adapters"; out={"e3_refitted":"e3","e3_published":"e3_pub","syll":"syll"}[k]
if k=="syll":
    sys.path.insert(0,str(AD/"syllable_gen_e")); import syllable as Y; Y.B=W; t=Y.texts("refit",r,range(base,base+n))[0]
else:
    sys.path.insert(0,str(AD)); import e3_adapter as E; E.B=W; E.init(r); prm=E.params(r,k[3:]); g=E.Fast(E.TR,m=prm["m"]); g.learn_lengths(E.TR); lay=E.read(W/f"give/{r}.layout.txt",r); t="\n".join("\n".join(E.text(g.write(lay,prm,base+i),i)) for i in range(n))+"\n"
(W/f"texts/{out}.{r}.txt").write_text(t,encoding="utf8")
