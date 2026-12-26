"""tables.py -> tables.txt, tables.json : boards per set-up, stored scores of Kestrel, skribe, drift, echo beside the newcomers. Redraws: tests inside kinds, and texts (no redraw of judged sheets)."""
import os,sys; os.environ["VAR"]="deal1"; from pathlib import Path; MY=Path(__file__).resolve().parent; sys.dont_write_bytecode=True; PG=MY.parents[1]/"round2/kestrel_attack/pages"; sys.path.insert(0,str(PG)); from cfg import *
VS=["deal1","deal2","deal3","deal4","deal5","it","s2","s2p"]; OLD_=["kestrel","skribe","drift","echo"]; FIT=len(sys.argv)>1; VS=["deal1","s2","s2p"] if FIT else VS; NEW_=["line2_bat","line2_pub","line3_bat","grille_pub"]+(["line2_fit","line3_fit","grille_fit"] if FIT else []); I=OLD_+NEW_; g=np.random.default_rng(3); N=2000
TIX=[[ALL.index(k) for k in TESTS[i]] for i in range(1,8)]; P={};D={};RP={};RS_={};Z={}
for v in VS:
    O=pickle.load(open(PG/f"w/{v}/score.pkl","rb")); d=pickle.load(open(PG/f"w/{v}/det.pkl","rb")); n=pickle.load(open(MY/f"s/{v}.pkl","rb")); RS_[v]=list(O["R"])
    for r in O["R"]:
        R=O["R"][r]; RP[v,r]=np.array([pts(zed(R,{k:R[k][2]},k)) for k in ALL]); D["REAL",v,r]=d["REAL",r]
        for i in I:
            M=O["M"][i,r] if i in OLD_ else n["M"][i,r]; assert len(M)==12; P[i,v,r]=np.array([[pts(zed(R,m,k)) for k in ALL] for m in M]); Z[i,v,r]=np.array([np.nanmean([zed(R,m,k) for m in M]) for k in ALL]); 
            if i!="echo": D[i,v,r]=d[i,r] if i in OLD_ else n["D"][i,r]
tot=lambda p,pk=TIX:100*np.mean([np.mean(p[...,ix],axis=-1) for ix in pk],axis=0)
C={(i,v):np.mean([tot(P[i,v,r].mean(0)) for r in RS_[v]]) for i in I for v in VS}; RC={v:np.mean([tot(RP[v,r]) for r in RS_[v]]) for v in VS}; ID=[i for i in I if i!="echo"]; T2={(i,v):np.mean([np.mean(D[i,v,r]) for r in RS_[v]]) for i in ID+["REAL"] for v in VS}
print("# 34 tests, 12 texts per program and match (bat = battle's settings, fit = short refit on the set-up's own learning sheets, pub = published)\n%-10s"%""+" ".join(f"{v:>6s}" for v in VS)+"   mean  | worst to best single match"); print("%-10s"%"REAL"+" ".join(f"{RC[v]:6.1f}" for v in VS)+f"  {np.mean(list(RC.values())):6.1f}")
for i in I: q=[float(tot(P[i,v,r].mean(0))) for v in VS for r in RS_[v]]; print("%-10s"%i+" ".join(f"{C[i,v]:6.1f}" for v in VS)+f"  {np.mean([C[i,v] for v in VS]):6.1f}  | {min(q):.0f} to {max(q):.0f}")
print("\n# detective, right answers in %%, 6 texts\n%-10s"%""+" ".join(f"{v:>6s}" for v in VS)+"   mean  | lowest to highest match")
for i in ["REAL"]+ID: q=[float(np.mean(D[i,v,r])) for v in VS for r in RS_[v]]; print("%-10s"%i+" ".join(f"{T2[i,v]:6.1f}" for v in VS)+f"  {np.mean([T2[i,v] for v in VS]):6.1f}  | {min(q):.0f} to {max(q):.0f}")
ALLM=[(v,r) for v in VS for r in RS_[v]]
print("\n# single matches out of",len(ALLM),"in which the newcomer beats: Kestrel, skribe, drift, echo (34 tests) | Kestrel, skribe, drift (detective); set-ups out of",len(VS),"the same way")
for i in NEW_: f=lambda a,x:float(tot(P[a,x[0],x[1]].mean(0))); h=lambda a,x:float(np.mean(D[a,x[0],x[1]])); print(f"{i:10s}",[sum(f(i,x)>f(o,x) for x in ALLM) for o in OLD_],"|",[sum(h(i,x)<h(o,x) for x in ALLM) for o in OLD_[:3]]," set-ups",[sum(C[i,v]>C[o,v] for v in VS) for o in OLD_],"|",[sum(T2[i,v]<T2[o,v] for v in VS) for o in OLD_[:3]])
B={(i,v):np.zeros(N) for i in I for v in VS}
for b in range(N):
    pk=[[ix[j] for j in g.integers(len(ix),size=len(ix))] for ix in TIX]
    for i in I:
        for v in VS: B[i,v][b]=np.mean([tot(P[i,v,r][g.integers(12,size=12)].mean(0),pk) for r in RS_[v]])
A={i:np.mean([B[i,v] for v in VS],axis=0) for i in I}
print("\n# lead over the newcomer, 34 tests, mean of set-ups [95% of redraws], share above 0; smallest lead in one set-up and its share")
for i in NEW_:
    for o in OLD_: v=min(VS,key=lambda v:C[o,v]-C[i,v]); x=A[o]-A[i]; print(f"{o:8s} over {i:10s} {np.mean([C[o,w]-C[i,w] for w in VS]):+6.1f} [{np.percentile(x,2.5):+.1f} to {np.percentile(x,97.5):+.1f}] {100*np.mean(x>0):5.1f}%   smallest {C[o,v]-C[i,v]:+5.1f} in {v} ({100*np.mean(B[o,v]>B[i,v]):.0f}%)")
print("\n# points per kind, mean of set-ups: "+", ".join(KN[k] for k in range(1,8)))
for i in I: print("%-10s"%i+" ".join(f"{100*np.mean([np.mean([P[i,v,r].mean(0)[ix].mean() for r in RS_[v]]) for v in VS]):5.0f}" for ix in TIX))
print("\n# tests Kestrel misses by 2 or more in at least half of the matches: mean miss (matches missed) per program")
for j,k in enumerate(ALL):
    f=lambda i:[Z[i,v,r][j] for v,r in ALLM]; s=max((1,-1),key=lambda s:sum(s*x>=2 for x in f("kestrel")))
    if sum(s*x>=2 for x in f("kestrel"))>=len(ALLM)/2: print(f"{k:28s}"+" | ".join(f"{i} {np.nanmean(f(i)):+.1f} ({sum(s*x>=2 for x in f(i))})" for i in ['kestrel','skribe']+NEW_))
json.dump(dict(tests={f"{i}|{v}":C[i,v] for i in I for v in VS},det={f"{i}|{v}":T2[i,v] for i in ID for v in VS}),open(MY/("tables_fit.json" if FIT else "tables.json"),"w"),default=float,indent=1)
