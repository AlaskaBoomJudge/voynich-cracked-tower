import sys,glob,os; sys.argv=["x"]; exec(open("levels/anchors.py",encoding="utf8").read().split('J=[("Latin')[0]); sys.path.insert(0,"guides")
n=21700
def row(k,w):
    w=w[:n]; c=Counter(w); return k,len(w),len(c),sum(v==1 for v in c.values()),100*sum(v for _,v in c.most_common(10))/len(w),sum(map(len,w))/len(w)
R=[]
for h,k in(("2","VOYNICH B scribe 2"),("23","VOYNICH B scribes 2+3")): 
    P=voy(h); R.append(row(k,[w for p in P for w in p]))
ab=[w for nn,L in PG if (meta.get(nn) or {}).get("L")=="B" for l in L for w in l[0]]; R.append(row("VOYNICH B, all",ab)); R.append(row("VOYNICH A, all",[w for nn,L in PG if (meta.get(nn) or {}).get("L")=="A" for l in L for w in l[0]]))
print("all of B:",len(ab),"words,",len(set(ab)),"different")
for p in sorted(glob.glob(B+"*.txt")):
    w=norm(open(p,encoding="utf8",errors="ignore").read()); w=[x for x in w if not re.fullmatch(r"[ivxlcdm]+",x) or x in("i","di","mi","vi","dixi")]
    if len(w)>=n: i=(len(w)-n)//4; R.append(row(os.path.basename(p)[:-4],w[i:i+n]))
R.append(row("oldturkish_dede_korkut",norm(open("data/raw/old_turkish/turkish_dede_korkut_dresden.txt",encoding="utf8",errors="ignore").read())))
R.append(row("german_lm",norm(open("data/raw/rt2026/lm_german.txt",encoding="utf8",errors="ignore").read())))
R.append(row("FAKE self-copying",norm(open("data/raw/rt2026/data__controls__selfcitation__selfcite_seed1.txt",encoding="utf8").read())))
try:
    from langany import gospel
    for l in("Spanish","English","Hungarian","Turkish","Hebrew","Korean","Latin","Italian","German","Finnish"):
        try:
            s=gospel(l,n); w=[y for x in s for y in (x[1] if isinstance(x,tuple) else x)]; R.append(row("gospels "+l,w))
        except BaseException as e: print("no",l,repr(e)[:90])
except BaseException as e: print("gospel loader",repr(e)[:200])
print(f"{'text':58s} words  different  once  top-ten%  length")
for r in sorted(R,key=lambda r:r[2]): print(f"{r[0]:58s}{r[1]:6d}{r[2]:9d}{r[3]:7d}{r[4]:8.0f}{r[5]:8.1f}")
