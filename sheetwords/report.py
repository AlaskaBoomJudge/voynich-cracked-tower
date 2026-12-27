"""Tables from known.pkl, bake.pkl, voynich.pkl. Yes/no rules fixed before the Voynich was run."""
import pickle,csv,sys; import numpy as np; from collections import defaultdict
sys.path[:0]=["sheetwords"]; from pathlib import Path; H=Path("sheetwords")
def yes(d):
    q=d["q2"]; f=lambda i:max(d["p_a"][i],d["p_b"][i])
    return dict(q1=max(d["p_deal"],f(0)),alone=q.get("p_far",1),spread=1-q.get("p_crowd",0),travel_sheet=f(1),travel_any=f(2))   # each: p for "like a book"
SC=dict(q1=lambda d:d["obs"][0]/max(d["a"][0],d["b"][0]),alone=lambda d:d["q2"].get("far",0),spread=lambda d:-d["q2"].get("crowd",0),travel_sheet=lambda d:d["obs"][1]/max(d["a"][1],d["b"][1]),travel_any=lambda d:d["obs"][2]/max(d["a"][2],d["b"][2]))
CTRL=("control_","shuffled","raw","naibbe")
def line(d):
    o=d["obs"];q=d["q2"]; n=len(d["gn"])
    return (f"Q1 {o[0]:.2f} (a {d['a'][0]:.2f} b {d['b'][0]:.2f}; p deal {d['p_deal']:.4f} a {d['p_a'][0]:.3f} b {d['p_b'][0]:.3f}, a+ {d['a+'][0]:.2f} p {d['p_a+'][0]:.3f}) | private {o[3]:.0f} (a {d['a'][3]:.0f} b {d['b'][3]:.0f}) clear {o[4]:.0f} (a {d['a'][4]:.1f} b {d['b'][4]:.1f}) | "
      f"Q2 farther {q.get('far',np.nan):+.2f} p {q.get('p_far',1):.3f}/{q.get('p_close',1):.3f} one sign off {q.get('one',np.nan):.2f} others {q.get('one_other',np.nan):.2f} near-copies x{q.get('crowd',np.nan):.2f} p {q.get('p_crowd',1):.3f} | Q3 sheet {o[1]:.2f} (a {d['a'][1]:.2f} b {d['b'][1]:.2f}) p {max(d['p_a'][1],d['p_b'][1]):.3f} any {o[2]:.2f} (a {d['a'][2]:.2f} b {d['b'][2]:.2f}) p {max(d['p_a'][2],d['p_b'][2]):.3f}")
def dist(d): return "   same page / leaf / sheet / next leaf / other: real "+" ".join(f"{x:.1f}" for x in d["obs"][-5:])+" | a "+" ".join(f"{x:.1f}" for x in d["a"][-5:])+" | b "+" ".join(f"{x:.1f}" for x in d["b"][-5:])
K=pickle.load(open(H/"known.pkl","rb")); print("KNOWN TEXTS",len(K))
for j,d in K: print(*j,d["words"],"\n   ",line(d))
C=defaultdict(list)
for (kind,n,l,o,k),d in K:
    c="cipher of a real book (Naibbe)" if "naibbe" in n else "controls made of real Voynich words" if any(x in n for x in CTRL) else "Timm stream, "+o if kind=="stream" else "fakes" if kind=="fake" else kind+", "+o
    C[l,c].append((n,d))
print("\nHIT RATES (share with p<=.05), and mean size"); T=list(SC)
for k,v in sorted(C.items()): print(f"{k[0]:6s}{k[1]:38s} n {len(v):3d} "+"  ".join(f"{t} {np.mean([yes(d)[t]<=.05 for _,d in v]):.2f}" for t in T)+f"   Q1 size {np.mean([SC['q1'](d) for _,d in v]):.2f}  crowded near-copies {np.mean([d['q2'].get('p_crowd',1)<=.05 for _,d in v]):.2f}")
print("\nBOOKS AGAINST FAKES (each fake program one vote). Right = mean of (books said yes, fakes said no); order = chance that a book scores above a fake")
for l in("small","full"):
    for o in("pamphlet","bound"):
        F=defaultdict(list)
        for (kind,n,ll,oo,k),d in K:
            if ll==l and not any(x in n for x in CTRL) and (kind=="fake" or kind=="stream" and oo==o): F[n].append(d)
        for bk in("book","loose"):
            B=C.get((l,bk+", "+o)); 
            if not B or not F: continue
            print(f"  {l:6s}{o:9s}{bk:6s} books {len(B)} fake programs {len(F)}: "+"  ".join(f"{t} right {(np.mean([yes(d)[t]<=.05 for _,d in B])+1-np.mean([np.mean([yes(d)[t]<=.05 for d in v]) for v in F.values()]))/2:.0%} order {np.mean([(SC[t](b)>SC[t](x))+.5*(SC[t](b)==SC[t](x)) for _,b in B for v in F.values() for x in v]):.2f}" for t in T))
print("  Split by family of fake (small layout, one vote per family; streams in pamphlet order):"); FM=defaultdict(list); fam=("timm","markelov","wheel","letter_chain","stream_position","self_citation","skribe","pen","jackdaw","e3","syllable","grille","line","kestrel")
for (kind,n,l,o,k),d in K:
    if l=="small" and kind in("fake","stream") and not any(x in n for x in CTRL) and o!="bound": FM[next(f for f in fam if f in n.split("/")[-1])].append(yes(d))
BP=[yes(d) for _,d in C["small","book, pamphlet"]]
for t in("q1","travel_sheet","travel_any"):
    h={f:np.mean([y[t]<=.05 for y in v]) for f,v in FM.items()}; b=np.mean([y[t]<=.05 for y in BP]); cp=[h[f] for f in("timm","self_citation","markelov","skribe","pen")]; print(f"    {t}: "+" ".join(f"{f} {x:.2f}" for f,x in h.items())+f" | right, all families {(b+1-np.mean(list(h.values())))/2:.0%}; only programs that copy from their own page or sheet (timm, self_citation, markelov, skribe, pen) {(b+1-np.mean(cp))/2:.0%}")
D={(n,l,o):d for (k,n,l,o,_),d in K if k=="book"}; x=[(D[n,l,o],d) for (k,n,l,o,_),d in K if k=="disguised"]
print(f"\nDisguised books: {len(x)}; largest change in measured values {max(abs(a['obs']-b['obs']).max() for a,b in x):.2g}; yes/no changes {sum((yes(a)[t]<=.05)!=(yes(b)[t]<=.05) for a,b in x for t in T)} of {len(x)*len(T)}")
if (H/"bake.pkl").exists():
    B=[d for _,d in pickle.load(open(H/"bake.pkl","rb"))]; print(f"\nFALSE ALARMS on {len(B)} memory-free chain texts of the Voynich (leaned to leaf and sheet): "+"  ".join(f"{t} {np.mean([yes(d)[t]<=.05 for d in B]):.2f}" for t in T)+"  | Q1 with a+ too "+f"{np.mean([max(yes(d)['q1'],d['p_a+'][0])<=.05 for d in B]):.2f}")
if (H/"voynich.pkl").exists():
    V=pickle.load(open(H/"voynich.pkl","rb")); print("\nVOYNICH")
    for k,d in V.items():
        print(*k,d["words"],"lean",dict(d["lean"]),"\n   ",line(d)); print(dist(d)); print("    by group: "+" | ".join(f"{g} {d['obs'][5+i]:.2f} (a {d['a'][5+i]:.2f} p {d['p_a'][5+i]:.3f}, b {d['b'][5+i]:.2f} p {d['p_b'][5+i]:.3f}, a+ p {d['p_a+'][5+i]:.3f})" for i,g in enumerate(d["gn"])))
    I={(r[1],r[2],r[3]):r for r in V["IT","full"]["q2"]["rows"]}; w=csv.writer(open(H/"private_words.csv","w",newline="",encoding="utf8")); ex=lambda s:"".join({"T":"cth","K":"ckh","P":"cph","F":"cfh","C":"ch","S":"sh"}.get(c,c) for c in s)
    w.writerow("rank,word (EVA),sheet,leaves,group,uses on first leaf,uses on second leaf,uses in same group,uses in all pages read,pages (page:uses),nearest common word,signs apart,chance of this many on the sheet,also private in IT2a,in clearest 30".split(","))
    import run as S
    for i,r in enumerate(V["ZL","full"]["q2"]["rows"]):
        f=[s["fol"] for s in S.SJ if s["k"]==r[3]][0]; pg=[(p,sum(l.count(r[2]) for l in L)) for p,L in S.ZL.items()]; pg=[f"{p}:{n}" for p,n in pg if n]; row=[i+1,ex(r[2]),r[3],"f%d+f%d"%tuple(f),r[1],*r[4],r[10],r[5]," ".join(pg),ex(r[6]),r[7],f"{r[0]:.2g}","yes" if (r[1],r[2],r[3]) in I else "no","yes" if i<30 else ""]; w.writerow(row)
        if i<30: print("  ",*row)
    print("  private in ZL",len(V["ZL","full"]["q2"]["rows"]),"in IT",len(I),"in both",len({(r[1],r[2],r[3]) for r in V["ZL","full"]["q2"]["rows"]}&set(I)))
