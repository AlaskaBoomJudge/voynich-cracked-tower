from fair import *
def j(a): i,r=a; X=store.get(i,r)[:10]; return i,r,([s34(t,r,n) for n,t in enumerate(X)],det1(X,r))
if __name__=="__main__":
    R=defaultdict(dict)
    with PPE4() as p:
        for i,r,o in p.map(j,[(i,r) for i in("line","grille","grille_pub","kestrel") for r in ROUNDS]): R[i][r]=o
    for i in R: print(row(i,R[i]))
