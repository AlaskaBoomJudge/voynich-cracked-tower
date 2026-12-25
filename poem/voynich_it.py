from four import *
for tr,f in(("IT","../../replication/IT2a-n.txt"),):
    if f is None:
        g=glob.glob(R+"zl/*IT*")+glob.glob(R+"*/IT*")+glob.glob(R+"**/IT2a*",recursive=True); f=os.path.relpath(g[0],R) if g else None; print("IT file",f)
    if not f: continue
    for h in("1","23","2","3"):
        P=voy(f,h); n=sum(map(len,P)); z,i=rhyme(P); q=inner([[(l[0],0,0,0) for l in p] for p in P]); s,a,b,S=groups(P)
        print(f"{tr} scribe {h}: lines {n} | A rhyme z {z:.1f} ({i}) | A2 {q[1:].max():.1f} at {q[1:].argmax()+2}, next word {q[0]:.1f}")
        print(f"    B two groups explain {s:.2f}: ends {a} starts {b} rows {S.round(2).tolist()}")
        if h in("1","23"):
            c=lambda k:[[l[0][k] for l in p if not l[1] and len(l[0])>3] for p in P]; print("    D first words",column(c(0)).round(1),"second",column(c(1)).round(1),"third",column(c(2)).round(1),"last",column(c(-1)).round(1),flush=True)
