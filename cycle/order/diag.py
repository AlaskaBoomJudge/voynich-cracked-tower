from pages_practice import *
T={h:[] for h in "123"}; pr=[]
for s in range(25):
    rng=np.random.default_rng(900+s); u=make("fitted levels",rng); X,Xa,Xb,_,_=feats(u); D.fit(X,Xa,Xb); [T[h].append(D.th[h]) for h in "123"]; e=np.linalg.eigvalsh(D.M@D.M.T); pr.append(1/(e**2).sum())
print("order leaf sheet quire side f3 f10 f30 alone")
for h in "123": print(h,"true",TH[h].round(3),"est",np.mean(T[h],0).round(3),"sum",TH[h].sum().round(3),np.mean(T[h],0).sum().round(3))
print("effective directions, estimated",np.mean(pr),"true about 8 or fewer")
