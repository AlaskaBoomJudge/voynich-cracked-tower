"""Skeptic's own statistics. Fixed list, every line printed. One-sided p."""
import csv,json,numpy as np; from collections import defaultdict
OLD=('f104v','f115r','f105r'); rng=np.random.default_rng(11); f=float
def load(fn):
    R=list(csv.DictReader(open(fn,encoding='utf8'))); 
    for r in R: r['y']=f(r['y']); r['x']=f(r['x'])
    return R
def poly(v,y,deg=1):
    g=np.isfinite(v); return v-np.polyval(np.polyfit(y[g],v[g],deg),y) if g.sum()>deg+2 else v*np.nan
def table(R,sk='star',sv='dark',wv='dark',js=(1,2,3),deg=1,extra=(),near=2,wmean=None):
    """per page: columns star, words, extra star cols, extra word cols; page trend out of each; ordered by y"""
    P={}
    for p in dict.fromkeys(r['page'] for r in R):
        S=sorted([r for r in R if r['page']==p and r['kind']==sk],key=lambda r:r['y']); L=defaultdict(list)
        for r in R:
            if r['page']==p and r['kind']=='word': L[int(r['line'])].append(r)
        K=[k for k in sorted(L) if any(int(r['j'])<=3 for r in L[k])]; ly=np.array([np.mean([r['y'] for r in L[k] if int(r['j'])<=3]) for k in K]); sy=np.array([r['y'] for r in S]); i=np.argsort(abs(sy[:,None]-ly),1)[:,:near]
        w=lambda c:np.nanmean(poly(np.array([np.mean([f(r[c]) for r in L[k] if int(r['j']) in js] or [np.nan]) for k in K]),ly,deg)[i],1)
        s=lambda c:poly(np.array([f(r[c]) for r in S]),sy,deg)
        P[p]=dict(X=np.array([s(sv),w(wv)]+[s(c) for c in extra]+[w(c) for c in extra]),sy=sy,ly=ly,ov=np.array([f(r.get('overlap') or 0) for r in S]),red=np.array([r['color']=='RED' for r in S]),x=np.array([r['x'] for r in S]),id=[r['id'] for r in S],top=ly.min(),bot=ly.max())
    return P
def cen(X): X=X[:,np.isfinite(X).all(0)]; return X-X.mean(1,keepdims=True)
def pc(O):
    X=np.concatenate(O,1)
    if len(X)>2: X=X[:2]-X[:2]@X[2:].T@np.linalg.pinv(X[2:]@X[2:].T)@X[2:]
    return X[0]@X[1]/np.sqrt(X[0]@X[0]*(X[1]@X[1]))
def shift(O,n=4000,mode='shift',ns=1):
    r=pc(O); e=[]
    for _ in range(n):
        Z=[]
        for X in O:
            Y=X.copy(); m=X.shape[1]; ix=(np.arange(m)+rng.integers(m))%m if mode in('shift','flip') else rng.permutation(m)
            if mode=='flip' and rng.random()<.5: ix=ix[::-1]
            own=[0]+list(range(2,2+(len(X)-2)//2)); Y[own]=X[own][:,ix]; Z.append(Y)
        e.append(pc(Z))
    return r,(1+(np.array(e)>=r-1e-12).sum())/(n+1),np.std(e)
def show(nm,O,**k): r,p,s=shift(O,**k); print(f'{nm:66s} r {r:+.3f} sd {s:.3f} p {p:.4f} n {sum(x.shape[1] for x in O)}',flush=True); return r
fr=lambda P,sel=None:[c for p in P if p not in OLD and (c:=cen(P[p]['X'] if sel is None else P[p]['X'][:,sel(P[p])])).shape[1]>=4]
if __name__=="__main__":
    A=load('starink/measure.csv'); B=load('starink/attack/own.csv')
    print('A. helper numbers, my statistics'); PA=table(A); OA=fr(PA); show('main, slide',OA); show('main, slide or mirror',OA,mode='flip'); show('main, full shuffle',OA,mode='perm')
    # swap pages: star column of page p against word column of page q at the same relative height; keeps all smoothness and margin-to-margin geometry
    pg=[p for p in PA if p not in OLD]
    M={}
    for p in pg:
        s=PA[p]; g=np.isfinite(s['X']).all(0); u=(s['sy'][g]-s['top'])/(s['bot']-s['top'])
        for q in pg:
            t=PA[q]; h=np.isfinite(t['X'][1]); z=np.interp(u,(t['sy'][h]-t['top'])/(t['bot']-t['top']),t['X'][1][h]); X=np.array([s['X'][0][g],z]); X-=X.mean(1,keepdims=True); M[p,q]=(X[0]@X[1],X[0]@X[0],X[1]@X[1])
    sw=lambda pr:(lambda m:m[0]/np.sqrt(m[1]*m[2]))(np.sum([M[a,b] for a,b in pr],0)); r=sw(zip(pg,pg)); e=[]
    while len(e)<10000:
        o=rng.permutation(len(pg))
        if (o!=np.arange(len(pg))).all(): e.append(sw([(pg[i],pg[j]) for i,j in enumerate(o)]))
    e=np.array(e); print(f'main, words from ANOTHER page at same height: r {r:+.3f} null {e.mean():+.3f} sd {e.std():.3f} p {(1+(e>=r).sum())/(len(e)+1):.4f}')
    for d in (2,3): show(f'curve of degree {d} out',fr(table(A,deg=d)))
    dif=lambda O:[np.diff(x,axis=1) for x in O]
    r=pc(dif(OA)); e=[pc(dif([np.array([np.roll(x[0],rng.integers(x.shape[1])),x[1]]) for x in OA])) for _ in range(4000)]; print(f'star-to-next-star steps against word steps: r {r:+.3f} p {(1+(np.array(e)>=r).sum())/4001:.4f}')
    # false-alarm rate of the slide test: smooth random series with no link, true positions, same detrending
    for tau in (.05,.1,.2,.4):
        hit=0
        for _ in range(300):
            O=[]
            for p in pg:
                s=PA[p]; H=s['bot']-s['top']; o=[]
                for y in (s['sy']/H,s['sy']/H):
                    c=np.exp(-abs(y[:,None]-y)/tau); v=np.linalg.cholesky(c+1e-6*np.eye(len(y)))@rng.normal(size=len(y))+.5*rng.normal(size=len(y)); o.append(poly(v,y))
                O.append(cen(np.array(o)))
            hit+=shift(O,n=200)[1]<=.05
        print(f'false alarms at .05 with NO link, drift length {tau} of page: {hit/3:.1f}%',flush=True)
    print('B. my own pixels'); 
    for sk in ('star','tips'):
        for c,n in (('dG','green'),('dR','red light'),('dB','blue')): P=table(B,sk,c,c); show(f'{sk}, {n}',fr(P))
    P=table(B,'star','dG','dG'); 
    show('no star touching a word box',fr(P,lambda s:s['ov']==0)); show('skin out',fr(table(B,'star','dG','dG',extra=('skin',)))); show('stroke width out',fr(table(B,'star','dG','dG',extra=('width',)))); show('skin and width out',fr(table(B,'star','dG','dG',extra=('skin','width'))))
    show('skin as the star, skin as the words',fr(table(B,'star','skin','skin'))); show('width against width',fr(table(B,'star','width','width')))
    for nm,j in (('words 4-6',(4,5,6)),('word 1',(1,)),('word 2',(2,)),('word 3',(3,)),('words 2-3',(2,3)),('word 4',(4,))): show('own pixels, '+nm,fr(table(B,'star','dG','dG',js=j)))
    show('own pixels, helper test: absolute x of star out',[cen(np.vstack([P[p]['X'],poly(P[p]['x'],P[p]['sy']),poly(P[p]['x'],P[p]['sy'])])) for p in P if p not in OLD])
    print('C. does the last-word-of-line-above check have power?')
