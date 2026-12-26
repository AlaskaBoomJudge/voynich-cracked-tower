from lib import *
G=groups()["bathing, scribe 2"]; P=[(k,n,l) for k,ps in G.items() for n,l in ps]; ix={n:i for i,(_,n,_) in enumerate(P)}; sh=[k for k,_,_ in P]; n=len(P)
for kind in("words","pairs","threes"):
    S=matrix([l for *_,l in P],kind); print(kind)
    for a,b in(("f84v","f78r"),("f81v","f75r"),("f78v","f81r")):
        v=S[ix[a],ix[b]]; diff=[S[i,j] for i in range(n) for j in range(n) if P[i][1][-1]=="v" and P[j][1][-1]=="r" and sh[i]!=sh[j]]
        ra=[S[ix[a],j] for j in range(n) if P[j][1][-1]=="r" and sh[j]!=sh[ix[a]]]; print(f"  {a}|{b} {v:+.3f}; best rectos on other sheets for {a}: rank {1+sum(x>v for x in ra)} of {len(ra)}; share of all back-front pairs across sheets as alike {np.mean([x>=v for x in diff]):.2f}")
