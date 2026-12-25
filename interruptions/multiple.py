"""Transfer the one-gap spelling model to repeated interruptions on other sheets."""
from pathlib import Path
import sys,itertools
out=Path(__file__).resolve().parent
sys.path.insert(0,str(out.parent/'replication'))
from readers import *
from breaks import Edge
import locate
def multigroups(code='ZL',join=False):
    raw=rawbody(code)
    for p in paragraphs(records(code)):
        for r in p:
            ss=segments(raw[loc(r)],join)
            ts=r.words(not join)
            assert ts==sum(ss,[])
            if len(ss)<3 or not all(ss) or not all(map(ok,ts)) or len(ts)<=len(ss):continue
            cuts=set(np.cumsum(list(map(len,ss)))[:-1])
            yield [Edge(r.page,r.locus,r.hand,j,len(ts),ts[j-1],ts[j],'gap' if j in cuts else 'plain',False) for j in range(1,len(ts))]
def predict(model='ESCW',code='ZL',join=False):
    train=list(locate.candidates(code,join));multi=list(multigroups(code,join))
    predictions=[]
    for h in [0,1]:
        tr=[g for g in train if g[0].half!=h]
        te=[g for g in multi if g[0].half==h]
        assert not {meta[g[0].page]['sheet'] for g in tr}&{meta[g[0].page]['sheet'] for g in te}
        # No actual flags supplied to the predictor.
        from dataclasses import replace
        hidden=[[replace(e,tag='plain') for e in g] for g in te]
        p=locate.fit(tr,hidden,model)
        for g,v in zip(te,p):predictions.append((g,v))
    return predictions
def calc(g,v):
    # Most likely k-subset, distributing tied cutoff places uniformly.
    y=np.array([e.tag=='gap' for e in g]);k=int(sum(y));n=len(g)
    cutoff=sorted(v)[-k];tie=np.abs(v-cutoff)<1e-10;higher=(v>cutoff)&~tie
    weights=higher+tie*((k-higher.sum())/tie.sum())
    exact=float((y>=higher).all() and (y<=(higher|tie)).all())/math.comb(int(tie.sum()),int(k-higher.sum()))
    obs=set(np.flatnonzero(y)+1)
    sizes=np.diff([0,*sorted(obs),n+1])
    # Also take the true sizes and rotate/permutate intact lengths as a challenge.
    options=sorted(set(itertools.permutations(sizes)))
    if len(options)>1:
        scores=[sum(np.log(v[np.cumsum(o)[:-1]-1])) for o in options]
        true=scores[options.index(tuple(sizes))]
        ranks=np.isclose(scores,max(scores),atol=1e-9,rtol=0)
        win=float(abs(true-max(scores))<1e-9)/sum(ranks);chance=1/len(options)
    else:win=chance=np.nan
    return [k,n,weights[y].sum(),k*k/n,exact,1/math.comb(n,k),weights[y][0],weights[y][-1],k/n,win,chance]
def result(k='ESCW',code='ZL',join=False,save=False):
    pred=predict(k,code,join)
    data=np.array([calc(g,v) for g,v in pred])
    print(code,join,k,'N, gaps, hits, expected, entire, expected, first, last, expected, length challenge hits and expected')
    for j in [0,2,3,4]:
        z=data if not j else data[data[:,0]==j]
        print('any' if not j else j,len(z),np.round(np.nansum(z,0)[[0,2,3,4,5,6,7,8,9,10]],3))
    if not save:return
    with (out/'multiple.csv').open('w',newline='') as f:
        w=csv.writer(f);w.writerow(['page','locus','hand','half','line','gaps','possible','actual_after','predicted_after','correct','exact','scores'])
        for (g,v),z in zip(pred,data):
            r=g[0];shown=' '.join([g[0].a]+[e.b for e in g])
            k=int(z[0]);guess=sorted(np.argsort(-v)[:k]+1);truth=[e.pos for e in g if e.tag=='gap']
            assert z[4] in (0,1) and z[2]==len(set(truth)&set(guess))
            w.writerow([r.page,r.locus,r.hand,r.half,shown,k,len(g),' '.join(map(str,truth)),' '.join(map(str,guess)),int(z[2]),int(z[4]),' '.join('%.6f'%x for x in v)])
    for by in ('half','hand','page'):
        groups=defaultdict(list)
        for (g,v),z in zip(pred,data):groups[getattr(g[0],by)].append(z)
        if by!='page':
            for label,z in groups.items():print(by,label,len(z),np.round(np.sum(z,0)[[0,2,3,4,5]],2))
        else:
            print('pages',len(groups),'pages with exact hits',sum(np.sum(z,0)[4]>0 for z in groups.values()))
            values=np.array([np.sum(z,0) for z in groups.values()])
            boot=values[np.random.default_rng(638).integers(0,len(values),(10000,len(values)))].sum(1)
            print('gap gain CI',np.quantile((boot[:,2]-boot[:,3])/boot[:,0],[.025,.975]))
    print('whole correct examples',[(g[0].page,g[0].locus) for (g,v),d in zip(pred,data) if d[4]==1])
if __name__=='__main__':
    result(save=True)
    for model in ['P','E','S','ES','PESCW']:result(model)
    for code in ['IT','RF']:result(code=code)
    result(join=True)
