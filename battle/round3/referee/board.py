"""3. places with my own arithmetic from the raw numbers; the corrected grille and the unranked versions put in; Kestrel against the skribe redrawn"""
import pickle,json,numpy as np; from pathlib import Path
A=Path(__file__).resolve().parent; B=A.parents[1]; ld=lambda p:pickle.load(open(p,"rb")); RU,M=ld(A.parent/"judge1_main.pkl"); SUB,ZE=ld(A.parent/"judge1_redraw.pkl"); D2=ld(A.parent/"judge2_main.pkl"); L,D=ld(A/"score.pkl"); RS=("A1","A2","B1","B2")
T34=[[("Round one",t) for t in v] for v in json.load(open(B/"tests.json",encoding="utf8")).values() if v]; ONE=dict(join_kind=-1,pairs_js=1,first_js=1,last_js=1,par_js=1); LS=("Markelov","Quadrada","Beyer","SachekDenis","adourish","lingengyuan")
OWN=dict(markelov=0,markelov_rep=0,skribe=1,e3=2,syll=3,line=4,line1=4,line3=4,line4=4,line2_pub=4,grille=5,grille_pub=5,grille_fixed=5,grille_careful=5)
RK="markelov markelov_rep big stream echo drift chain shuffled skribe e3 syll kestrel pen jackdaw line grille".split()
def pt(k,v,c,e):
    z=(v-c)/e
    if k[0]=="Round one" and k[1] in ONE and z*ONE[k[1]]<0: z=0
    return min(1,max(0,(4-abs(z))/3)) if z==z else 0.
def P(ms,r,ks,zero=None): return np.array([[pt(k,m.get(k,np.nan),(RU[r][k][0] if zero is None else zero[1 if k[0]=="Round one" and k[1] in ONE else 0].get(k,np.nan)),RU[r][k][1]) for k in ks] for m in ms])
for (i,r),d in L.items():
    if i!="grille": M[i,r]=[d[n] for n in range(40)]
    else: print("control, old grille rescored",r,"biggest gap",max(abs(d[n][k]-M[i,r][n][k]) for n in d for k in RU[r] if k in M[i,r][n] and M[i,r][n][k]==M[i,r][n][k]))
IDS=sorted({i for i,_ in M}-{"REAL"}); s34={}; OL={}
for i in IDS:
    s34[i]=[np.mean([100*P(M[i,r],r,t).mean() for t in T34]) for r in RS]; OL[i]=[np.mean([100*P(M[i,r],r,[k for k in RU[r] if k[0]==l]).mean() for r in RS]) for l in LS]
def place(ids):
    R={i:[] for i in ids}
    for j in range(6):
        o=sorted([i for i in ids if OWN.get(i)!=j],key=lambda i:-OL[i][j])
        for a,i in enumerate(o): R[i].append(1+a*(len(ids)-1)/(len(o)-1))
    return {i:np.mean(v) for i,v in R.items()}
det=lambda o:100*np.mean([np.average([x[1] for x in t],weights=[x[2] for x in t]) for t in o["plain"]])
DT={i:np.mean([det((D if i.startswith("grille_") and i!="grille_pub" else D2)[i,r]) for r in RS]) for i in IDS}
base=place(RK); print("\nprogram | 34 tests, by match | six lists | average place | mean of the lists of others | detective | place on the three boards")
def line(i,ids,pl):
    q=lambda v,s:1+sum(s*v[x]>s*v[i]+1e-9 for x in ids if x!=i); m={x:np.mean(s34[x]) for x in ids}
    print(f"{i:15s} {m[i]:5.1f} {np.round(s34[i]).astype(int).tolist()} | {np.round(OL[i]).astype(int).tolist()} | {pl[i]:4.1f} | {np.mean([x for j,x in enumerate(OL[i]) if OWN.get(i)!=j]):.1f} | {DT[i]:.2f} | {q(m,1)} {q(pl,-1)} {q(DT,-1)}")
for i in RK: line(i,RK,base)
print("\nput in the place of the ranked version of the same author")
for i in ("line1","line3","line4","line2_pub","grille_pub","grille_fixed","grille_careful"): ids=[x for x in RK if x!=("line" if i[0]=="l" else "grille")]+[i]; line(i,ids,place(ids))
ids=[x for x in RK if x!="grille"]+["grille_fixed"]; n=place(ids); print("average places that move when the corrected grille replaces the old one:",{i:(round(base[i],2),round(n[i],2)) for i in ids if i in base and abs(base[i]-n[i])>.005})
print("\ndrift wheel on the detective: round two texts %.2f, round three texts %.2f"%(DT["drift"],np.mean([det(D["drift",r]) for r in RS])),"second detective new texts %.1f"%(100*np.mean([np.average([x[1] for x in t],weights=[x[2] for x in t]) for r in RS for t in D["drift",r]["boost"]])))
print("newcomers on the detective, hard and second:",{i:(round(100*np.mean([np.average([x[1] for x in D[i,r]["hard"]],weights=[x[2] for x in D[i,r]["hard"]]) for r in RS]),1),round(100*np.mean([np.average([x[1] for x in t],weights=[x[2] for x in t]) for r in RS for t in D[i,r]["boost"]]),1)) for i in("grille_fixed","grille_careful")})
# redraw, 34 tests
KS=sum(T34,[]); g=np.random.default_rng(77); N=40000; edge=np.cumsum([0]+[len(t) for t in T34])
def lead(a,b,scale):
    w=np.concatenate([g.multinomial(n,[1/n]*n,size=N)/n/len(T34) for n in np.diff(edge)],1); d=np.zeros(N)
    for r in RS:
        ks=[k for a_,k in ZE if a_==r]; pick=g.integers(len(ks),size=N)
        for i,s in ((a,1),(b,-1)): S=np.array([P(SUB[i,r,k],r,KS,ZE[r,k]).mean(0) for k in ks]); S-=S.mean(0); q=(g.multinomial(40,[1/40]*40,size=N)/40)@P(M[i,r],r,KS)+scale*S[pick]; d+=s*25*(q*w).sum(1)
    return d
print()
for a,b in (("kestrel","skribe"),("skribe","pen"),("pen","drift"),("drift","line"),("line","big"),("line","e3"),("shuffled","grille")):
    for sc in (1,2**.5): d=lead(a,b,sc); print(f"{a} over {b}, sheet swings x{sc:.2f}: {d.mean():+.1f} [{np.percentile(d,2.5):+.1f} to {np.percentile(d,97.5):+.1f}] ahead {100*(d>0).mean():.1f}%")
