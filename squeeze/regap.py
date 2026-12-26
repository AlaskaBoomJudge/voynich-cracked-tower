"""All gaps read again in the chosen way (see tune.txt)."""
from tune import *
V=(0,6,.55,2,"cr"); V2=(1.2,8,.45,4,"cr"); V3=(.8,8,.45,2,"cs")
A=pickle.load(open("squeeze/aligned.pkl","rb"))
for o in A:
    G=S[o["p"],o["line"]]; n=len(o["w"])
    for f,v in(("g",V),("glo",V2),("ghi",V3)): o[f]=np.array([gapof(G,o,j,*v) for j in range(n-1)])
pickle.dump(A,open("squeeze/aligned.pkl","wb")); print("done",len(A))
