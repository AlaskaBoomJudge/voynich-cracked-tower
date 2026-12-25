"""Does an exact middle word define a special distance? Compare the same two windows at each lag."""
from moves import *
def compare(ws,k=4):
    idx=defaultdict(list)
    for i,w in enumerate(ws):
        if w.hand not in '123':continue
        if i<k or i+k>=len(ws):continue
        idx[w.page,w.text,w.role].append(i)
    pairs=[(i,j) for ids in idx.values() for i,j in combinations(ids,2) if ws[i].line!=ws[j].line]
    seg=encode([w.segment for w in ws]);heads=encode([units(core(w.text))[0] for w in ws])
    sheet=encode([w.sheet for w in ws]);n=sheet.max()+1
    rng=np.random.default_rng(234)
    wt=rng.multinomial(n,[1/n]*n,size=4999)
    i,j=np.array(pairs).T
    def res(mask,lo,hi):
        a,b=i[mask],j[mask]
        x,y=heads[a-lo],heads[b-lo]
        z,v=heads[a+hi],heads[b+hi]
        delta=(x==z).astype(int)+(y==v)-(x==v)-(y==z)
        vec=np.bincount(sheet[a],weights=np.sign(delta),minlength=n)
        return vec/len(a),len(a),sum(delta>0),sum(delta!=0)
    def show(label,r):
        rate,L,w,t=r
        ci=np.percentile(50+50*(wt@rate)/(wt@mass),[2.5,97.5])
        print('%18s %6d pairs %d/%d decisive %.2f all %.2f [%.2f,%.2f]'%(label,L,w,t,100*w/max(1,t),50+50*rate.sum(),*ci))
    for left,right in [(k,1),(1,k),(2,2)]:
        match=(seg[i-left]==seg[i+right])&(seg[j-left]==seg[j+right])
        mass=np.bincount(sheet[i[match]],minlength=n)/match.sum()
        vals=[]
        for lo in range(1,left+1):
            for hi in range(1,right+1):
                r=res(match,lo,hi);show(f'-{lo} +{hi}',r);vals.append(r[0])
        d=50*(vals[0]-np.mean(vals[1:],axis=0));ci=np.percentile((wt@d)/(wt@mass),[2.5,97.5])
        print('nearest minus other percentage points %.2f [%.2f, %.2f]'%(d.sum(),*ci))
if __name__=='__main__':
    for code,j in [('ZL',False),('IT',False),('RF',False),('ZL',True)]:
        print(code,j);compare(stream(code,j))
