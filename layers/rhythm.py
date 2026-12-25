"""Test a common phase in the prefix stream. Preserve every page internally.
Only the phase origin of each page is randomized. Pool transitions, with no
pair spanning page boundaries. Synthetic control uses the Boccaccio poems.
"""
from acrostic import sonnets,get_stream,pagewise
from peel import *
def series(mode):
    if mode=='binary':
        t=[]
        for p in ps:
            seq=[w[0] for r in p if (w:=token(r)).startswith(('dch','dsh','ych','ysh'))]
            if seq:t.append((split(p),p[0].page,seq))
    else:t=get_stream(mode)
    pages=defaultdict(list)
    for _,page,seq in t:
        if seq:pages[page].append(seq)
    return pages
def scanner(pages,draws=1999,seed=401):
    rng=np.random.default_rng(seed)
    counts=Counter(x for pp in pages.values() for p in pp for x in p)
    keys={x:k for k,(x,n) in enumerate(counts.most_common(8))}
    K=len(keys)+(len(counts)>8)
    outputs=[];zlist=[]
    arr=[[np.array([keys.get(c,K-1) for c in seq]) for seq in pp] for pp in pages.values()]
    for period in range(2,9):
        shift=rng.integers(0,period,size=(draws+1,len(arr)))
        shift[0]=0
        # Per-page phase resets, continuous through the whole book, and paragraph resets.
        for alignment in ['page','book','paragraph']:
            block=np.zeros((len(arr),period,K*K),dtype='int32')
            pos=0
            for i,pp in enumerate(arr):
                if alignment=='page':pos=0
                for p in pp:
                    if alignment=='paragraph':pos=0
                    np.add.at(block[i],((np.arange(len(p)-1)+pos)%period,p[:-1]*K+p[1:]),1)
                    pos+=len(p)
            # Shuffle the starting phase independently for each page.
            # Calculate phase by transition chi-square, calibrate by shuffles.
            a=np.zeros((draws+1,period,K*K))
            for j in range(period):
                a+=((shift==j).astype(float)@np.roll(block,j,axis=1).reshape(len(arr),-1)).reshape(a.shape)
            exp=a.sum(2,keepdims=True)*a.sum(1,keepdims=True)/a[0].sum()
            x=(((a-exp)**2)/(exp+.5)).sum((1,2))
            z=(x-x.mean())/max(x.std(),1e-10)
            outputs.append((period,alignment,round(float(z[0]),3),float((x>=x[0]-1e-8).mean())))
            zlist.append(z)
    maxes=np.max(zlist,axis=0)
    return sorted(outputs,key=lambda r:-r[2]),maxes,float((maxes>=maxes[0]-1e-8).mean())
def run():
    maxima=[]
    for mode in ['one','four','four-only','binary']:
        pages=series(mode)
        x,m,p=scanner(pages)
        print(mode,len(pages),'pages, top 4 (period,alignment,z,p)',x[:4],'corrected',p)
        maxima.append(m)
    # Conservative Bonferroni correction across the four separately scanned streams.
    print('across streams',min(1,4*min((m>=m[0]-1e-8).mean() for m in maxima)))
    text=sonnets()
    # Positive control: merge a few letters to make a 16-symbol alphabet and
    # assign two base-four digits per symbol. Keep phase across the book.
    order=[x for x,_ in Counter(text).most_common()]
    control=[]
    for c in text:
        n=order.index(c)%16;control.extend(divmod(n,4))
    pages=series('four-only');pos=0
    for pp in pages.values():
        for s in pp:
            s[:]=control[pos:pos+len(s)];pos+=len(s)
    x,m,p=scanner(pages)
    print('positive control',pos,'digits',x[:4],'corrected',p)
if __name__=='__main__':run()
