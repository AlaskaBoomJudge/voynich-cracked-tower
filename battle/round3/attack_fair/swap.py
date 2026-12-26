"""(b) boards when another version of the newcomer is ranked in place of ours (their existing texts, first 20)"""
from fair import *
RU,M=pickle.load(open(R3/"judge1_main.pkl","rb")); D=pickle.load(open(R3/"judge2_main.pkl","rb")); LS=("Markelov","Quadrada","Beyer","SachekDenis","adourish","lingengyuan"); BASE=[i for i in RANKED if i not in("line","grille")]
def z1(k,v,z0,e):
    if v is None or not math.isfinite(v): return float("nan")
    z=(v-z0)/e
    return (z if z*ONE[k[1]]>0 else 0.) if k[0]=="Round one" and k[1] in ONE else z
C={}
for i in BASE+["line","line1","line3","line4","line2_pub","grille","grille_pub"]:
    a=[];o=[]
    for r in ROUNDS:
        mean=lambda k:np.mean([pts(z1(k,m.get(k),*RU[r][k][:2])) for m in M[i,r]]); a.append(100*np.mean([np.mean([mean(("Round one",x)) for x in TESTS[q]]) for q in TESTS])); o.append([100*np.mean([mean(k) for k in RU[r] if k[0]==l]) for l in LS])
    C[i]=(np.mean(a),np.mean(o,axis=0),100*np.mean([np.mean([total(x) for x in D[i,r]["plain"]]) for r in ROUNDS]))
def rk(ids):
    R=defaultdict(list)
    for j,l in enumerate(LS):
        o=sorted([i for i in ids if AUTHOR.get(i)!=l],key=lambda i:-C[i][1][j]); [R[i].append(1+a*(len(ids)-1)/(len(o)-1)) for a,i in enumerate(o)]
    return {i:np.mean(v) for i,v in R.items()}
for li,gr in (("line","grille"),("line2_pub","grille"),("line3","grille"),("line1","grille"),("line4","grille"),("line","grille_pub"),("line3","grille_pub")):
    ids=BASE+[li,gr]; q=rk(ids); p=lambda i,key:1+sum(key(x)<key(i) for x in ids); s=f"{li} + {gr}: "
    for i in(li,gr): s+=f"{i}: 34 tests {C[i][0]:.1f} place {p(i,lambda x:-C[x][0])}, outside lists average rank {q[i]:.1f} place {p(i,lambda x:q[x])}, detective {C[i][2]:.1f} place {p(i,lambda x:C[x][2])} | "
    print(s,"top three:",[sorted(ids,key=f)[:3] for f in (lambda x:-C[x][0],lambda x:q[x],lambda x:C[x][2])])
