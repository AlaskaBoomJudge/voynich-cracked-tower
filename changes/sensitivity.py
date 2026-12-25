"""Widen the candidate list, restore l in Hand 1, and change the space readings."""
from dictionary import *
def check(ws):
    ds=tokens(ws);sim,c=model(ds,set())
    roster={h:sorted(t for t in c[h,2] if min(c[h,0][t],c[h,1][t])>=(1 if t in ('r','l') else 8)) for h in hands}
    print('vocabulary',list(map(len,roster.values())))
    for h in '23':
        for p in (0,1,2):
            xs=roster['1'];ys=roster[h]
            d=sim('1',h,p,xs,ys,'profile')
            for a,b,x,y,ar,br,s in [('1',h,'r','l',xs,ys,d),(h,'1','l','r',ys,xs,d.T)]:
                z=s[ar.index(x)]
                print(a,x,'to',b,y,'fold',p,'rank',int(1+np.sum(z>z[br.index(y)]+1e-9)),'top',*[br[j] for j in np.argsort(-z)[:3]])
if __name__=='__main__':
    for c,j in [('ZL',False),('IT',False),('RF',False),('ZL',True)]:
        print(c,j);check(stream(c,j))
