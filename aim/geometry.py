"""Pair independent silhouettes at the observed positions and at placebo placements."""
from forms import *
def number(x):return round(float(x),5)
def keys(rows,fields):
    g=defaultdict(list)
    for a in rows:g[tuple(a[k] for k in fields.split())].append(a)
    return g
def candidates(recheck=False):
    bad=set((here/'doubtful.txt').read_text().split())
    exclude=set((here/'bands_exclude.txt').read_text().split())
    v=[]
    for a in read('anchors'):
        first=float(a['lscore'])>=.53 and float(a['uscore'])>=.60
        if a['hand'] not in '23' or (not first and not recheck):continue
        for k in 'ux uy bx by lx span lean upred target width pitch s dx'.split():a[k]=float(a[k])
        for k in 'agree other firm visual classified strong'.split():a[k]=int(a[k])
        a.update(clean=int(a['case'] not in bad and first),bands=int(a['case'] not in exclude),initial=int(first),
                 gap=a['by']-a['uy'],dist=number(a['ux']-a['bx']),
                 off=number(a['bx']-a['target']),short=int(a['pitch']<32),high=int(float(a['uscore'])>=.68 and float(a['lscore'])>=.63))
        v.append(a)
    return v

def lateral(a):
    # Estimate the center from both uprights, below the cap.
    m=a['mask']
    y,x=np.where(m[53:65]);x=x-50
    if len(x)<8:return 0.
    med=np.mean(x)
    l=x[x<med];r=x[x>=med]
    if not len(l) or not len(r):return 0.
    return np.clip(.5*(np.median(l)+np.median(r)),-5,6)

def arrangements(rows,selector='clean'):
    # Independently re-place a whole lower word or vary its position after the oval.
    # In either case the height difference and the upper letter remain fixed.
    results=defaultdict(list)
    for a in rows:
        j=a['case']
        results[j].append(('real',a['dist']))
        for d in [1,2,4,6,8,12]:
            for side in [-1,1]:results[j].append(('j'+str(d),a['dist']+side*d))
    good=[a for a in rows if a[selector]]
    for m,match in [('face','page letter pre'),('type','page kind letter pre'),('prior','page letter pre prior'),
                    ('word','page text'),('sheet','sheet hand letter pre kind'),('oval','page letter pre')]:
        for g in keys(good,match).values():
            for a in g:
                for b in g:
                    if a==b:continue
                    dx=a['ux']-(a['lx']+b['span'] if m=='oval' else a['target']+b['off'])
                    results[a['case']].append((m,dx))
    return results

def simulations(rows,options,cut,mode='normal'):
    # Coordinates in half reference pixels. All donors in a particular hand are equally weighted.
    templates=forms(cut)
    counts=Counter((a['hand'],a['sign']) for a in templates)
    bank=keys(templates,'hand sign')
    stats=[]
    for (h,k,l),items in keys(rows,'hand kind letter').items():
        hand=('3' if h=='2' else '2') if mode=='alternate' else h
        ups=bank[hand,k];lows=bank[hand,l]
        lower=np.zeros((len(lows),210,300),dtype='uint8')
        for i,u in enumerate(lows):lower[i,26:122,100:200]=u['mask']
        lower=lower.reshape(len(lows),-1)
        middle=np.array([lateral(u) for u in lows])
        curves=[]
        for u in ups:
            yy,xx=np.where(u['mask'])
            valid=yy>=26
            y=yy[valid]-24;x=xx[valid]-50
            curves.append((x,y))
        n=len(ups)*len(lows)
        requested=defaultdict(list)
        for r in items:
            for method,d in options[r['case']]:
                if mode!='normal' and method!='real':continue
                requested[round(r['gap']*2),int(round(d*2))].append((r['case'],method))
        # A finite grid permits exact averaging over every pair of donor shapes.
        result=defaultdict(list)
        table=sorted(requested)
        for i in range(0,len(table),64):
            chunk=table[i:i+64];dy,dx=np.array(chunk).T
            accum=np.zeros((len(chunk),7))
            for x,y in curves:
                if not len(x):continue
                ind=(100+y[None,:]-dy[:,None])*300+150+dx[:,None]+x[None,:]
                hit=lower[:,np.maximum(ind,0)].transpose(1,0,2)
                first=hit.argmax(2)
                yes=np.take_along_axis(hit,first[:,:,None],axis=2)[:,:,0]>0
                # Approximate midpoint of the first horizontal ink overlap,
                # counting further overlapping pixels within six columns.
                X=x[first]+dx[:,None]
                for add in range(1,7):
                    j=np.minimum(len(x)-1,first+add)
                    more=(first+add<len(x))&(y[j]==y[first])&((x[j]-x[first])==add)&(np.take_along_axis(hit,j[:,:,None],axis=2)[:,:,0]>0)
                    X=X+.5*more
                rel=X-middle
                accum[:,0]+=yes.sum(1)
                for j,z in enumerate([4,2,6]):
                    accum[:,1+j*2]+=(yes&(rel>z)).sum(1)
                    accum[:,2+j*2]+=(yes&(rel< -z)).sum(1)
            for key,sums in zip(chunk,accum):
                for item in requested[key]:result[item].append(sums/n)
        for (j,m),values in result.items():
            avg=np.mean(values,axis=0)
            stats.append(dict(case=j,hand=h,kind=k,letter=l,cut=cut,mode=mode,placement=m,positions=len(values),pairs=n,
                              **{k:number(r) for k,r in zip('p R L R1 L1 R3 L3'.split(),avg)},B=number(avg[0]-sum(avg[1:3]))))
        print(h,k,l,cut,mode,len(ups),len(lows),len(requested),flush=True)
    return stats

def run():
    a=candidates(True);opts=arrangements(a)
    save('sites',a)
    out=[]
    for cut,m in [(.34,'normal'),(.24,'pale'),(.46,'dark'),(.34,'alternate')]:
        out.extend(simulations(a,opts,cut,m))
        save('expectations',out)
    bands=[r for r in a if r['bands']]
    save('bands_expectations',simulations(bands,arrangements(bands,'bands'),.34))
if __name__=='__main__':run()
