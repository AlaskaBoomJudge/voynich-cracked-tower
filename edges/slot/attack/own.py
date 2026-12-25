"""Own engine: amounts as PHRASES, cleaned lists, whole entries. z for exactly-one and for spread, words shuffled among 3 neighbours."""
import sys;sys.path.insert(0,sys.argv[1])
from fakes import *
from practice import TEN
bad=set("vil vill vvll vvl vviil ili illi lilii vix i mi di vi ci li il lil illic civil vili lix xl".split())
NUM=set("due duo duas duos duabus duobus tre tres tria tribus quattro quatuor cinque quinque sei sex sette octo otto nove novem dieci diexe decem do doe dui zwen zway zwai zwei zwo czway czwo dry drey drei trey vier fier funff funf fumff sechs sex siben acht newn zehen czehen".split())
FR=set("halb halbs halben halbe mezo mezza mezzo meza dimidium dimidiam semis medium".split())
roman=re.compile(r"[xvj]|x{0,3}(ix|iv|v?[ij]{1,4}|v)|x{1,3}|xl|l|lx+")
unit=re.compile(r"lot|loth?|lott|pfunt|pfund|phunt|libr[ae]?|lib|libras|libram|on[czç]i?[aeh]|onze|dram\w+|quart[oaie]|quarter|scrup\w+|unci\w+|selibra\w*|sextari\w*|cyath\w*|scripul\w*|dra[cg]h?m\w*|manipul\w*|pugn\w+|mass|maß")
def cls(w,arab):
    if w in bad: return 0
    if w in NUM or w in FR or (w!="l" and roman.fullmatch(w)) or(arab and w.isdigit()): return 1
    return 2 if unit.fullmatch(w) else 0
JOIN={"e","et","vnd","de","di"}
def phrases(e,arab):
    c=[cls(w,arab) for w in e]; out=[];i=0
    while i<len(e):
        if c[i]:
            j=i+1
            while j<len(e) and (c[j] or(e[j] in JOIN and j+1<len(e) and c[j+1])): j+=1
            out.append(1);i=j
        else: out.append(0);i+=1
    return out
def z(X,K=2000,seed=5):
    r=np.random.default_rng(seed);n=len(X);L=np.array([len(x) for x in X]);cnt=np.array([sum(x) for x in X]); b=np.arange(n)//3
    S=np.zeros((K,n),int)
    for q in range(b[-1]+1):
        I=np.where(b==q)[0]; S[:,I]=r.multivariate_hypergeometric(L[I],int(cnt[I].sum()),size=K) if cnt[I].sum() else 0
    o=(cnt==1).sum();s=(S==1).sum(1); v=(cnt**2).sum(); w=(S**2).sum(1)
    return cnt.mean(),(o-s.mean())/max(.5,s.std()),o/n,s.mean()/n,(v-w.mean())/max(w.std(),.5)
print("amount PHRASES: per entry | exactly-one z (share, chance share) | bunching z (+ = bunched, - = even)")
for k in TEN+["trotula","egerton_herbs","guerrini"]:
    E=[e for e in BOOKS[k]() if 14<=len(e)<=115]
    for ar in((True,False)):
        E2=[e[1:] for e in E]; X=[phrases(e,ar) for e in E2]; m,a,o,s,v=z(X); print(f"{k:14s} digits {'yes' if ar else 'no '} n {len(X):3d} {m:.2f} | {a:+.1f} ({o:.2f},{s:.2f}) | {v:+.1f}")
print("\nplace of the winning word (0 start..1 end of entry; word number from start / from end, medians)")
for k,g in(("corema_w4",["machen"]),("corema_gr1",["machen"]),("corema_b4",["gib"]),("corema_w1",["gib"]),("apicius",["liquamen"]),("linnaeus",["foliis"])):
    E=[e for e in BOOKS[k]() if (14<=len(e)<=115 )]; P=[(i,len(e)-1-i) for e in E for i,w in enumerate(e) if w in g]
    X=[[int(w in g) for w in e] for e in E]; m,a,o,s,v=z(X); body=[[int(w in g) for w in e[8:-8]] for e in E if len(e)>20]; mb,ab,ob,sb,vb=z(body)
    print(k,g,f"per entry {m:.2f} exactly-one {o:.2f} vs {s:.2f} z {a:+.1f}; within first 6 words {np.mean([p<6 for p,_ in P]):.2f}, last 6 {np.mean([q<6 for _,q in P]):.2f}; body only {mb:.2f} z {ab:+.1f}")
