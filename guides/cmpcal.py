from compare import *
if __name__=="__main__":
    L=taka(); c=collections.Counter(w for _,x in L for w in x); W=[w for w,v in c.most_common() if v>=12]; t=pick(theirs("voynich-3.vec"),W); J=[(L,1,5,i,lr) for lr in(.05,.1) for i in(1,2)]+[(shall(L,1),1,5,1,.05),(shall(L,1),1,5,1,.1)]
    with Pool(6) as p: R=p.map(ft,J,chunksize=1)
    for j,v in zip(J,R): print("shuffled" if j[0] is not L else "Voynich","lr",j[4],"seed",j[3],agree2(t,pick(v,W)))
    print("two seeds of the copy:",agree2(pick(R[0],W),pick(R[1],W)))
