"""The Voynich, main tests. Then IT transcription as a second reading of the same pages (same scribe layouts, own line lengths)."""
import pickle
from lib import *
import lib
def show(h,W,tag):
    r=run(W,h); Z,ST=pickle.load(open(f"kabbalah/tables/clean_{h}.pkl","rb")); a,s,e=r; print(row(f"{tag}, scribe {h}",r))
    print("  anagram test:","FOUND" if a["z"]>=4 and a["ratio"]>=1.5*a["ctl"] else "not found","| steps strict:","FOUND" if s["zmax"]>=ST else "not found",f"(mark {ST:.1f}; clean chains up to {Z.max():.1f})","| evenness:","table-like" if e["chi"]<1 or e["rep"]<.5 and e["zrep"]<=-3 else "not table-like")
    o=np.argsort(-s["z"])[:4]; print("  four highest looks:","; ".join(f"lag {LOOK[i][0]} {LOOK[i][1]} z {s['z'][i]:.1f} share {100*s['share'][i]:.1f}% spread {10*s['spreads'][i]:.1f} chains {np.median(Z[:,i]):.1f} to {Z[:,i].max():.1f}" for i in o))
    (T,),suc=s["orders"]
    for f in(0,1):
        c=[0]
        while suc[f][c[-1]]!=0: c.append(int(suc[f][c[-1]]))
        print("  best circle, half",f+1,":"," ".join(T[i] if i<len(T) else "?" for i in c),flush=True)
for h in "123": show(h,LAY[h][1],"ZL")
# IT
meta_=meta; raw=open("replication/IT2a-n.txt",encoding="utf8",errors="replace").read(); PGI=[]
for l in raw.split("\n"):
    m=re.match(r"<(f[^.>,\s]+)>",l)
    if m: PGI.append((m[1],[])); continue
    m=re.match(r"<f[^>]*?,[@+*=&~/!]*(P\w*)[^>]*>\s*(.*)",l)
    if not m: continue
    t=re.sub(r"<->",".",m[2]); t=re.sub(r"<[^>]*>","",t); t=re.sub(r"\[([^:\]]*):[^\]]*\]",r"\1",t); t=re.sub(r"@\d+;","?",t); t=re.sub(r"[{}'!%]","",t); q=[join(x) for x in re.split(r"[.,\s]+",t) if x]
    if q: PGI[-1][1].append(q)
for h in "123":
    P=[p for p in PGI if meta.get(p[0],{}).get("H")==h and sum(map(len,p[1]))>=30]
    lib.LAY[h]=([(int(re.match(r"f(\d+)",n)[1]),[len(l) for l in L]) for n,L in P],[w for _,L in P for l in L for w in l]); print("IT words",len(lib.LAY[h][1])); show(h,lib.LAY[h][1],"IT")
