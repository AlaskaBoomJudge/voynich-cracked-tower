from plant import *
# how big were the study's planted totals and shares really (its own inject2 recipe, re-made without its counting noise)
for n in("1A","23B"):
    G=grp(n); T=target(G)
    for s in(.5,.7,.9):
        for k,K in(("w",12),("u",7)):
            v=[]
            for i in range(8):
                r=seed((n,s,k,i)); W=np.sqrt(s*T)*wheelpart(G,r,k,K); E=back(G,r,"real"); e=pm(G,W*0+E)*0+E@(G.Z*G.base[:,None]); E=E*np.sqrt((1-s)*T/(e**2).sum(1).mean()); v.append((tot(G,W)/T,tot(G,W+E)/T))
            print(n,k,"said wheel %.0f%% of a total of 1.00: wheel alone really %.2f, all together %.2f"%(100*s,*np.mean(v,0)))
    r=seed(1); a,b=plant(G,r,.5); print(" mine, half wheel: total / target %.2f"%np.mean([trace(*plant(G,seed(i),.5),G.Z)/T for i in range(10)]))
