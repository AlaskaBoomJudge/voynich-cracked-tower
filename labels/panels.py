"""Compare zodiac labels with circular text. EVA letters are transcription symbols."""
from pathlib import Path
import sys, itertools
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'vocabulary'))
from lexicon import *
out=Path(__file__).resolve().parent
def panels(section):
    return {p:list(g) for p,g in itertools.groupby((r for r in voynich.load() if r.section==section),lambda r:r.page)}
def clean(rr,mode='token'):
    for r in rr:
        ws=r.words(mode!='joined')
        if mode=='concat':ws=[''.join(ws)]
        if mode=='first':ws=ws[:1]
        if mode=='single' and len(ws)!=1:continue
        for w in ws:
            if ok(w):yield w
def vec(ws,letters='ae'):
    return np.array([[int(k in w) for k in letters] for w in ws])
def score(ws):
    v=vec(ws)
    return v[:,0]-v[:,1]
def counts(ws):
    a,e=vec(ws).sum(0)
    return [len(ws),a,e,round((a-e)/len(ws),4)]

def split(x):
    x=np.asarray(x);n=len(x);idx=np.arange(3,n-2)
    z=(x-x.mean()).cumsum()[idx-1]/np.sqrt(idx*(n-idx)/n)
    i=abs(z).argmax()
    return idx[i],abs(z[i])
def exact(x):
    # Count paths from empty set to full set that avoid all cuts as extreme as observed.
    n=len(x);i,best=split(x);cnt=np.zeros(1<<n,dtype=np.int64);cnt[0]=1
    z=x-x.mean()
    for mask in range(1,1<<n):
        members=[j for j in range(n) if mask>>j&1]
        k=len(members)
        if 3<=k<=n-3 and abs(z[members].sum())/math.sqrt(k*(n-k)/n)>=best-1e-10: continue
        cnt[mask]=sum(cnt[mask^(1<<j)] for j in members)
    return i,round(best,5),round(1-cnt[-1]/math.factorial(n),7)

def scan(v,letters):
    # Simultaneous max statistic for pairs and allowable cutpoints
    pairs=list(itertools.combinations(range(len(letters)),2))
    a,b=np.array(pairs).T
    x=v[:,a]-v[:,b]; sd=x.std(0);sd[sd==0]=1.;x=(x-x.mean(0))/sd
    n=len(x);idx=np.arange(3,n-2);denom=np.sqrt(idx*(n-idx)/n)
    z=x.cumsum(0)[idx-1]/denom[:,None]; observed=abs(z).max(0)
    for j in np.argsort(-observed)[:8]:
        print(letters[a[j]]+'-'+letters[b[j]],idx[abs(z[:,j]).argmax()],round(observed[j],3))
    # enumerate in batches; inner product with all subsets makes permutation fast
    mask=np.arange(1<<n);M=((mask[:,None]>>np.arange(n))&1)
    maxima=abs(M@x).max(1)
    rng=np.random.default_rng(333)
    rand=(1<<rng.random((99999,n)).argsort(axis=1)).cumsum(axis=1)[:,idx-1]
    null=(maxima[rand]/denom).max(axis=1)
    k=pairs.index((letters.index('a'),letters.index('e')))
    print('adjusted a-e and best p',*(round((1+sum(null>=v-1e-8))/100000,6) for v in (observed[k],max(observed))))
def main():
    groups=panels('Z');items=list(groups.items());blocks=[]
    for p,rr in items:
        blocks.append(([r for r in rr if r.kind=='L'],[r for r in rr if r.kind=='C']))
    letters=sorted({k for rr in groups.values() for w in clean(rr) for k in w if k.isalpha() and sum(any(k in v for v in clean(s)) for s in groups.values())>=6})
    print('letters',''.join(letters))
    with (out/'zodiac.csv').open('w',newline='') as f,(out/'readings.csv').open('w',newline='') as g:
        w=csv.writer(f);w.writerow(['page','label_loci','clean_whole','a','e','balance','ring_words','ring_a','ring_e','ring_balance','difference'])
        wr=csv.writer(g);wr.writerow(['page','locus','block','reading','readable','a','e'])
        for (p,rr),(ll,cc) in zip(items,blocks):
            h=counts(list(clean(ll,'concat')));r=counts(list(clean(cc)))
            row=[p,len(ll),*h,*r,round(h[-1]-r[-1],4)]
            print(*row);w.writerow(row)
            block=0
            for l in ll:
                if l.marker=='@':block+=1
                v='.'.join(l.tokens)
                wr.writerow([p,l.locus,block,v,int(ok(v)),int('a' in v),int('e' in v)])
    for mode in ['concat','token','first','single','joined']:
        d=np.array([[vec(list(clean(ll,mode)),letters).mean(0),vec(list(clean(cc,'joined' if mode=='joined' else 'token')),letters).mean(0)] for ll,cc in blocks])
        x=d[:,:,letters.index('a')]-d[:,:,letters.index('e')]
        print(mode,'cut/score/exact two-sided order p: label, ring, paired',exact(x[:,0]),exact(x[:,1]),exact(x[:,0]-x[:,1]))
        for part in (blocks[:7],blocks[7:]):
            print(' L/C n,a,e,bal',counts([v for ll,_ in part for v in clean(ll,mode)]),counts([v for _,cc in part for v in clean(cc,'joined' if mode=='joined' else 'token')]))
        if mode=='concat':
            print('paired differences',np.round(x[:,0]-x[:,1],3))
            scan(d[:,0]-d[:,1],letters)
            print('labels only')
            scan(d[:,0],letters)
    for sel in [lambda w:w.startswith('ot'),lambda w:w.startswith('ok'),lambda w:w.startswith(('ok','ot')),lambda w:not w.startswith(('ok','ot')),lambda w:len(w)==5,lambda w:len(w)==6,lambda w:len(w)==7,lambda w:len(w)>=8]:
        print('subset',*[counts([v for ll,_ in part for v in clean(ll,'concat') if sel(v)]) for part in (blocks[:7],blocks[7:])])
    for part in (blocks[:7],blocks[7:]):
        v=[v for ll,_ in part for v in clean(ll,'concat')]; print('a only, e only, both, neither',Counter(('a' in w,'e' in w) for w in v))
        print('prefix',Counter(w[:2] for w in v).most_common(10),'ending',Counter(w[-2:] for w in v).most_common(10))
if __name__=='__main__':main()
