"""All tables of round two -> report2.txt, board.json"""
import os
from store import *; from detective import FAM,total as dtot
LS=("Markelov","Quadrada","Beyer","SachekDenis"); RS=list(ROUNDS); g=np.random.default_rng(2)
RU,M=pickle.load(open(R2/"judge1_main.pkl","rb")); SUB,ZE=pickle.load(open(R2/"judge1_redraw.pkl","rb")); CP=pickle.load(open(R2/"judge1_copy.pkl","rb")); D2=pickle.load(open(R2/"judge2_main.pkl","rb")); DR=pickle.load(open(R2/"judge2_rare.pkl","rb"))
TK={i:[("Round one",k) for k in TESTS[i]] for i in TESTS}; ALLT=sum(TK.values(),[]); OUT={l:{r:[k for k in RU[r] if k[0]==l] for r in RS} for l in LS}
def z1(k,v,z0,e):
    if v is None or not math.isfinite(v): return float("nan")
    z=(v-z0)/e
    if k[0]=="Round one" and k[1] in ONE: z=z if z*ONE[k[1]]>0 else 0.
    return z
Z={}   # (id, round) -> texts x tests
KEYS_={r:ALLT+sum((OUT[l][r] for l in LS),[]) for r in RS}
for (i,r),ms in M.items(): Z[i,r]=np.array([[z1(k,m.get(k),*RU[r][k][:2]) for k in KEYS_[r]] for m in ms])
PT=lambda z:np.where(np.isfinite(z),np.clip((4-np.abs(z))/3,0,1),0.)
P={k:PT(v) for k,v in Z.items()}
S={}   # sheet redraws: id, round -> draws x tests (centered)
for r in RS:
    ks=[k for (a,k) in ZE if a==r]
    for i in RANKED:
        q=[]
        for k in ks:
            zj,zl=ZE[r,k]; q.append(np.mean([PT(np.array([z1(t,m.get(t),(zl if t[1] in ONE and t[0]=="Round one" else zj).get(t,np.nan),RU[r][t][1]) for t in KEYS_[r]])) for m in SUB[i,r,k]],axis=0))
        q=np.array(q); S[i,r]=q-q.mean(0)
IX={r:{t:j for j,t in enumerate(KEYS_[r])} for r in RS}; K7=range(1,8)
def score1(p,r,pick=None): return 100*np.mean([np.mean([p[IX[r][t]] for t in (TK[k] if pick is None else pick[k])]) for k in K7])
def lists(p,r,pick=None): return [100*np.mean([p[IX[r][t]] for t in (OUT[l][r] if pick is None else pick[l,r])]) for l in LS]
mean={k:v.mean(0) for k,v in P.items()}
J1={i:{r:score1(mean[i,r],r) for r in RS} for i in RANKED+SIDES+CHEAT+["REAL"]}; OL={i:np.mean([lists(mean[i,r],r) for r in RS],axis=0) for i in J1}
def ranks(OL_,ids):
    """average rank over lists; an author's own programs are out of his list"""
    R=defaultdict(list)
    for j,l in enumerate(LS):
        o=sorted([i for i in ids if AUTHOR.get(i)!=l],key=lambda i:-OL_[i][j])
        n=len(o)
        for a,i in enumerate(o): R[i].append(1+a*(len(ids)-1)/(n-1))   # lists of different length are stretched to 1..11
    return {i:float(np.mean(R[i])) for i in ids}
AR=ranks(OL,RANKED)
def dscore(o): return dtot(o)
DE={i:{r:100*np.mean([dtot(x) for x in D2[i,r]["plain"]]) for r in RS} for i in RANKED+SIDES+CHEAT+["REAL"]}; HA={i:{r:100*dtot(D2[i,r]["hard"]) for r in RS} for i in DE if "hard" in D2[i,"A1"] and "hard" in D2[i,"B1"]}; BO={i:np.mean([100*np.mean([dtot(x) for x in D2[i,r]["boost"]]) for r in RS]) for i in DE}
# redraws
N=int(os.environ.get("REDRAWS",2000)); b1={i:np.zeros(N) for i in RANKED}; bo=np.zeros((N,len(RANKED))); bd={i:np.zeros(N) for i in RANKED}
AC={(i,r):(np.array([[x[1] for x in o] for o in D2[i,r]["plain"]]),np.array([x[2] for x in D2[i,r]["plain"][0]],float)) for i in RANKED for r in RS}
for b in range(N):
    pick={k:[TK[k][j] for j in g.integers(len(TK[k]),size=len(TK[k]))] for k in K7}; po={(l,r):None for l in LS for r in RS}
    for l in LS:
        names=sorted(set(sum((OUT[l][r] for r in RS),[]))); w=[names[j] for j in g.integers(len(names),size=len(names))]
        for r in RS: s=set(OUT[l][r]); po[l,r]=[t for t in w if t in s]
    dr={r:int(g.integers(len(S["drift",r]))) for r in RS}; sh_={r:g.integers(len(AC["drift",r][1]),size=len(AC["drift",r][1])) for r in RS}; O={}
    for i in RANKED:
        q={r:P[i,r][g.integers(40,size=40)].mean(0)+S[i,r][dr[r]] for r in RS}; b1[i][b]=np.mean([score1(q[r],r,pick) for r in RS]); O[i]=np.mean([lists(q[r],r,po) for r in RS],axis=0)
        v=[]
        for r in RS: a,w=AC[i,r]; t=a[g.integers(len(a),size=len(a))].mean(0)[sh_[r]]; v.append(np.average(t,weights=w[sh_[r]]))
        bd[i][b]=100*np.mean(v)
    R=ranks(O,RANKED); bo[b]=[R[i] for i in RANKED]
bo={i:bo[:,j] for j,i in enumerate(RANKED)}
def order(v,sign): return sorted(RANKED,key=lambda i:sign*v[i])
def table(name,v,b,sign,fmt):
    o=order(v,sign); print(f"\n## {name}: order, 95% range, and how often it stays ahead of the next one / behind the leader")
    first=Counter(min(RANKED,key=lambda i:sign*b[i][k]) for k in range(N))
    for a,i in enumerate(o):
        nx=o[a+1] if a+1<len(o) else None; p=100*np.mean(sign*b[i]<sign*b[nx]) if nx else float("nan"); l=100*np.mean(sign*b[o[0]]<sign*b[i]); print(f"{a+1:2d} {LABEL[i]:34s}{fmt%v[i]}  [{fmt%np.percentile(b[i],2.5)} to {fmt%np.percentile(b[i],97.5)}]  ahead of next {p:4.0f}%  leader ahead of it {l:4.0f}%  first in {first[i]/N*100:.0f}%")
    return o
if __name__=="__main__":
    avg=lambda d:float(np.mean([d[r] for r in RS])); T1={i:avg(J1[i]) for i in J1}; TD={i:avg(DE[i]) for i in DE}
    print("# JUDGE 1a: the 34 tests of round one\n"+f"{'':36s}{'score':>6s}{'A':>5s}{'B':>5s}{'pass':>6s} | "+" ".join(f"{KN[k][:11]:>11s}" for k in K7))
    KD={i:{k:100*np.mean([np.mean([mean[i,r][IX[r][t]] for t in TK[k]]) for r in RS]) for k in K7} for i in J1}; PA={i:np.mean([np.sum(np.mean(np.abs(Z[i,r][:,:34])<2,axis=0)) for r in RS]) for i in J1}
    for i in ["REAL"]+order(T1,-1)+["-"]+SIDES+CHEAT:
        if i=="-": print("  not ranked"); continue
        print(f"{LABEL[i]:36s}{T1[i]:6.1f}{(J1[i]['A1']+J1[i]['A2'])/2:5.0f}{(J1[i]['B1']+J1[i]['B2'])/2:5.0f}{PA[i]:6.1f} | "+" ".join(f"{KD[i][k]:11.0f}" for k in K7)+"  "+str([round(J1[i][r]) for r in RS]))
    o1=table("34 tests",T1,b1,-1,"%.1f")
    print("\n# JUDGE 1b: other people's lists only (score of 100 on each list; own author's list in brackets, not counted)\ntests used:",{l:[len(OUT[l][r]) for r in RS] for l in LS})
    for i in ["REAL"]+order(AR,1)+SIDES+CHEAT: print(f"{LABEL[i]:36s}"+(f"average rank {AR[i]:5.1f} | " if i in AR else " "*21+"| ")+" ".join(f"{l} "+(f"({OL[i][j]:.0f})" if AUTHOR.get(i)==l else f" {OL[i][j]:.0f} ") for j,l in enumerate(LS))+f" | mean without own {np.mean([OL[i][j] for j,l in enumerate(LS) if AUTHOR.get(i)!=l]):.1f}")
    o2=table("average rank over other people's lists",AR,bo,1,"%.1f")
    print("\n# JUDGE 2: the detective, right answers in % (50 = cannot tell)")
    for i in ["REAL"]+order(TD,1)+SIDES+CHEAT:
        print(f"{LABEL[i]:36s}{TD[i]:6.1f} {[round(DE[i][r]) for r in RS]} hard "+(f"{avg(HA[i]):5.1f} {[round(HA[i][r]) for r in RS]}" if i in HA else "  -  ")+f" second detective {BO[i]:5.1f}"+(f" rare signs shown {100*np.mean([np.mean([dtot(x) for x in DR[i,r]['plain']]) for r in RS]):5.1f}" if (i,'A1') in DR else "")+" | one family only: "+" ".join(f"{FAM[f]} {100*np.mean([np.mean(D2[i,r]['fam'][f]) for r in RS]):.0f}" for f in range(7)))
    o3=table("detective",TD,bd,1,"%.1f")
    from scipy.stats import spearmanr; v=lambda d:[d[i] for i in RANKED]; print("\nagreement of judges (rank correlation): 34 tests and outside lists %.2f, 34 tests and detective %.2f, outside lists and detective %.2f, detective and second detective %.2f"%(spearmanr(v(T1),[-x for x in v(AR)])[0],spearmanr(v(T1),[-x for x in v(TD)])[0],spearmanr(v(AR),v(TD))[0],spearmanr(v(TD),v(BO))[0]))
    json.dump(dict(j1=T1,kinds=KD,passes=PA,rank=AR,lists={i:list(OL[i]) for i in OL},det=TD,hard={i:avg(HA[i]) for i in HA},second=BO,o1=o1,o2=o2,o3=o3,ahead={n:{f"{a}>{c}":float(np.mean(s*b[a]<s*b[c])) for a in RANKED for c in RANKED if a!=c} for n,b,s in (("j1",b1,-1),("rank",bo,1),("det",bd,1))}),open(R2/"board.json","w"),default=float,indent=1)
