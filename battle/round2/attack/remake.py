"""Leak check: remake the battle's own outside texts from folders built anew, which hold only the learning file and a layout of x's. Same seeds: is it the same text, letter for letter?"""
import sys,subprocess,re; from pathlib import Path
H=Path(__file__).resolve().parent; W=H/"w/new"; TX=H.parent/"texts"; PY=[sys.executable,"-W","ignore","-X","utf8","-B"]; V=H/"w/remake"; (V/"give").mkdir(parents=True,exist_ok=True); (V/"texts").mkdir(exist_ok=True)
for f in (W/"give").glob("*"): (V/"give"/f.name).write_bytes(f.read_bytes())
body=lambda p,n:"\n".join(x for x in re.split(r"@text \d+\n",p.read_text(encoding="utf8"))[1:n+1])
for r in ("A1","A2","B1","B2"):
    lay=(V/f"give/{r}.layout.txt").read_text(encoding="utf8"); assert {w for x in lay.splitlines() if x[:2] in("P ","L ") for w in x[2:].split()}=={"x"}
    subprocess.run(PY+[str(H/"sk_run.py"),str(W/f"sk_{r}"),str(V/f"give/{r}.layout.txt"),str(V/f"texts/skribe.{r}.txt"),"1","2"],check=True,env={k:v for k,v in __import__("os").environ.items() if k!="PYTHONPATH"})
    for k,s in (("e3_refitted","7000"),("e3_published","7000"),("syll","9000")): subprocess.run(PY+[str(H/"ext_run.py"),str(V),r,k,s,"2"],check=True)
    print(r,{a:body(V/f"texts/{a}.{r}.txt",2).strip()==body(TX/f"{b}.{r}.txt",2).strip() for a,b in dict(skribe="skribe_as_published",e3="e3_refitted",e3_pub="e3_published",syll="syllable_refitted").items()},flush=True)
