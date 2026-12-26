"""(c) newcomers' texts: made again from (1) the same layout, (2) a layout whose words are replaced by other words. Same seeds. Must be byte for byte the files that were judged."""
import sys,shutil,random,re,hashlib; from pathlib import Path; from concurrent.futures import ProcessPoolExecutor
H=Path(__file__).resolve().parent; R3=H.parent; B=R3.parent; sys.path.insert(0,str(R3))
def go(a):
    kind,i,m=a; import rivals as R; D=H/"dummy"/kind; R.B=D; R.H=D; R.wj((i,m)); x=(D/f"texts/{i}.{m}.txt").read_bytes(); y=(R3/f"texts/{i}.{m}.txt").read_bytes(); return kind,i,m,x==y,sum(p!=q for p,q in zip(x.split(b"\n"),y.split(b"\n")))
if __name__=="__main__":
    g=random.Random(3)
    for k in ("same","other"):
        (H/"dummy"/k/"give").mkdir(parents=True,exist_ok=True); shutil.copy(R3/"fits.json",H/"dummy"/k/"fits.json")
        for m in ("A1","A2","B1","B2"):
            shutil.copy(B/f"give/{m}.learn.txt",H/f"dummy/{k}/give/{m}.learn.txt"); s=(B/f"give/{m}.layout.txt").read_text(encoding="utf8"); body=[l for l in s.splitlines() if l[:2] in("P ","L ")]; 
            if k=="same": print(m,"different words in the given layout:",sorted({w for l in body for w in l[2:].split()}))
            else: s="\n".join(l[:2]+" ".join(g.choice(("daiin","qokeedy","zebra","p","chamfm")) for _ in l[2:].split()) if l[:2] in("P ","L ") else l for l in s.splitlines())+"\n"
            (H/f"dummy/{k}/give/{m}.layout.txt").write_text(s,encoding="utf8")
    J=[(k,i,m) for k in ("same","other") for i in ("line2","line1","line3","line4","line2_pub","grille","grille_pub") for m in ("A1","A2","B1","B2")]
    with ProcessPoolExecutor(4) as p:
        for o in p.map(go,J): print(*o,flush=True)
    shutil.rmtree(H/"dummy")
