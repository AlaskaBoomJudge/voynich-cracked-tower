"""Project a plume location without looking at the target word's box at all.
Use the preceding word, an ordinary transcription space, and text one row above.
"""
from overhead import *
from scipy.stats import hypergeom
def generate(code,join):
    data=matches(code,join)
    w,ix=indices(code,join)
    scale={p:float(np.median([b[3] for b in v])) for p,v in coords.items()}
    for (p,l),v in data.items():
        top=data.get((p,l-1));s=scale[p]
        if not top or len(top)<2:continue
        for j,b in v.items():
            if b['q']==-1:continue
            i=ix[p,str(l),j]
            t=w[i+1]
            assert t.before=='plain' and t.j==j+1 and t.page==p and t.locus==str(l)
            x=b['x']+b['w']+.28*s
            above=[a for a in top.values() if a['x']-.10*s-1e-8<=x<=a['x']+a['w']+.10*s+1e-8]
            if not above:continue
            def covers(typ,x0):
                return any((a['text'].startswith(typ) if typ=='q' else a['text'].endswith(typ)) and
                       abs(x0-(a['x']+.10*s if typ=='q' else a['x']+a['w']-.12*s))<=.12*s+1e-8 for a in above)
            Q=covers('q',x);Y=covers('y',x)
            after='' if i+2>=len(w) or w[i+2].before!='plain' else w[i+2].text
            typ='ch' if t.text.startswith('ch') else 'sh' if t.text.startswith('sh') else 'tall' if re.match('^c?[kptf]',t.text) else 'other'
            # Estimate row pitch via neighboring word centers only, excluding
            # both the target and all upper boxes around the projected site.
            pitch=None
            if typ in ('sh','ch'):
                def samples(v,omit):
                    return {a['j']:(a['x']+.5*a['w'],a['y']+.5*a['h']) for a in v.values() if a['j'] not in omit}
                high=samples(top,{a['j'] for a in above});low=samples(v,{j+1})
                ds=[]
                for lo,y in low.values():
                    if abs(x-lo)>3*s or not high:continue
                    hi,y2=min(high.values(),key=lambda u:abs(u[0]-lo))
                    if abs(hi-lo)<=.65*s and 0<y-y2<1.8*s:ds.append((y-y2)/s)
                if len(ds)>=2:pitch=round(float(np.median(ds)),5)
            yield dict(page=p,line=l,j=t.j,hand=t.hand,sheet=t.sheet,role=t.role,prev=b['text'],text=t.text,
                    typ=typ,tail=t.text[2:],sh=int(typ=='sh'),q=int(after.startswith('q')) if after else -1,
                    right=b['x']+b['w'],predicted=round(x,3),hit=int(Q or Y),upper_q=int(Q),upper_y=int(Y),pitch=pitch)
def precision(rows,mode):
    gs=defaultdict(list)
    for a in rows:gs[groupkey(a,mode)].append(a)
    blocks=defaultdict(lambda:np.zeros(2));P=np.array([1.]);ex=obs=0
    for g in gs.values():
        n=len(g);m=sum(a['sh'] for a in g);h=sum(a['hit'] for a in g)
        if not (0<h<n and 0<m<n):continue
        a=sum(r['hit']*r['sh'] for r in g)
        blocks[g[0]['sheet']]+=np.array([a*(n-m-h+a)/n,(m-a)*(h-a)/n])
        P=np.convolve(P,hypergeom.pmf(np.arange(h+1),n,m,h))
        obs+=a;ex+=m*h/n
    if not blocks:return {}
    v=np.array(list(blocks.values()))
    boot=v[np.random.default_rng(204).integers(len(v),size=(20000,len(v)))].sum(axis=1)
    lo,hi=np.quantile(boot[:,0]/np.maximum(boot[:,1],1.e-9),[.025,.975])
    left=v.sum(axis=0)-v
    return dict(lo=round(float(lo),3),hi=round(float(hi),3),drop_max=round(float((left[:,0]/np.maximum(left[:,1],1.e-9)).max()),3),
                tail_p=float(P[abs(np.arange(len(P))-ex)>=abs(obs-ex)-1e-8].sum()))
def run():
    out=[];full=[];prec=[];pitch=[]
    for code,join in [('ZL',False),('ZL',True),('IT',False),('RF',False)]:
        name=code+('_join' if join else '')
        allrows=list(generate(code,join))
        rows=[a for a in allrows if a['typ'] in ['sh','ch']]
        if name=='ZL':
            writecsv('prior_only.csv',rows)
            print(len(rows),len({r['page'] for r in rows}),Counter((a['hit'],a['sh']) for a in rows))
        for h in ['all',*'12345']:
            sub=[r for r in rows if h in ('all',r['hand'])]
            for mode in ['page','word','q','row']:
                z=[a for a in sub if mode!='q' or a['q']>=0]
                info=dict(reading=name,hand=h,match=mode)
                a=compare(z,mode)
                out.append(dict(**info,n=len(z),**a))
                if h=='all':
                    prec.append(dict(**info,**precision(z,mode)))
                    if name=='ZL':print(mode,a,prec[-1])
        for k in ['sh','ch','bench','tall','other']:
            sub=[dict(r,sh=int(r['typ'] in ('sh','ch') if k=='bench' else r['typ']==k)) for r in allrows]
            n=sum(a['hit'] for a in sub)
            r=dict(reading=name,opening=k,under=sum(a['hit']*a['sh'] for a in sub),total_under=n,elsewhere=sum((1-a['hit'])*a['sh'] for a in sub),total_elsewhere=len(sub)-n,**compare(sub,'page'))
            if name=='ZL':print(k,r['under'],n,r['elsewhere'],r['total_elsewhere'],r['mh'])
            full.append(r)
        # Global thirds of usable pitch estimates, with page and role adjustment in each.
        pitched=[a for a in rows if a['pitch']!=None]
        cuts=np.quantile([r['pitch'] for r in pitched],[1/3,2/3])
        for k in range(3):
            z=[a for a in pitched if np.searchsorted(cuts,a['pitch'])==k]
            r=dict(reading=name,third=k+1,n=len(z),low=min(a['pitch'] for a in z),high=max(a['pitch'] for a in z),**compare(z,'page'))
            if name=='ZL':print('pitch',k+1,r['n'],r['low'],r['high'],r['mh'])
            pitch.append(r)
    writecsv('prior_tests.csv',out);writecsv('prior_uncertainty.csv',prec)
    writecsv('all_openings.csv',full);writecsv('pitch.csv',pitch)
if __name__=='__main__':run()
